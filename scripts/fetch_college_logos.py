"""Download logos for catalog colleges that do not have one yet.

For each college in data/college_catalog.json without a file in
assets/college_logos/, this looks up the college's English Wikipedia article,
reads the infobox logo (or wordmark, then seal/image as a fallback), and saves
the original file from Wikimedia as assets/college_logos/<slug>.<ext>.

Run from the project folder:
    python3 scripts/fetch_college_logos.py
Re-download one college:
    python3 scripts/fetch_college_logos.py --force "Fordham University"
Replace the known-bad logos (blank white files, wrong images):
    python3 scripts/fetch_college_logos.py --replace-bad
"""

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data" / "college_catalog.json"
LOGO_DIR = ROOT / "assets" / "college_logos"
REPORT = ROOT / "assets" / "college_logos" / "_logo_sources.json"
API = "https://en.wikipedia.org/w/api.php"
UA = "STEMPathwaysNYC-logo-fetch/1.0 (https://stempathwaysnyc.com)"
MAX_BYTES = 3_000_000

# Catalog name -> Wikipedia article title (only where the name differs).
WIKI_TITLES = {
    "BMCC": "Borough of Manhattan Community College",
    "LaGuardia Community College": "LaGuardia Community College",
    "CUNY Hunter College": "Hunter College",
    "CUNY Queens College": "Queens College, City University of New York",
    "SUNY New Paltz": "State University of New York at New Paltz",
    "SUNY Farmingdale": "Farmingdale State College",
    "SUNY Oneonta": "State University of New York at Oneonta",
    "Rochester Institute of Technology": "Rochester Institute of Technology",
    "University of Connecticut": "University of Connecticut",
    "University of Maryland": "University of Maryland, College Park",
    "North Carolina A&T State University": "North Carolina A&T State University",
    "College of New Jersey": "The College of New Jersey",
    "Washington University in St. Louis": "Washington University in St. Louis",
    "UNC Chapel Hill": "University of North Carolina at Chapel Hill",
    "Indiana University Bloomington": "Indiana University Bloomington",
    "Texas A&M University": "Texas A&M University",
    "Miami University (Ohio)": "Miami University",
    "University of Minnesota Twin Cities": "University of Minnesota",
    "St. John's University (NY)": "St. John's University (New York City)",
    "Marist University": "Marist University",
    "Iona University": "Iona University",
}

# Existing logos that were white-on-transparent (invisible on white),
# the wrong image, or a fragment. --replace-bad re-downloads these.
BAD_LOGOS = [
    "CUNY City Tech", "CUNY Baruch College", "CUNY Brooklyn College",
    "Queensborough Community College", "Bronx Community College",
    "Kingsborough Community College", "Binghamton University", "SUNY Geneseo",
    "Northeastern University", "Wentworth Institute of Technology",
    "Hofstra University", "CUNY Medgar Evers College",
    "Buffalo State University", "University of Pennsylvania",
    "University at Albany",
]

WIKI_TITLES.update({
    "CUNY City Tech": "New York City College of Technology",
    "CUNY Baruch College": "Baruch College",
    "CUNY Brooklyn College": "Brooklyn College",
    "CUNY Medgar Evers College": "Medgar Evers College",
    "SUNY Geneseo": "State University of New York at Geneseo",
    "Buffalo State University": "Buffalo State University",
    "University at Albany": "University at Albany, SUNY",
})

# Infobox parameters to try, best first.
PARAMS = ["logo", "wordmark", "image_name", "image", "seal"]


def get_json(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json", "formatversion": 2})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")


def has_logo(name):
    return any((LOGO_DIR / f"{slug(name)}{ext}").is_file() for ext in (".svg", ".png", ".webp", ".jpg", ".jpeg"))


def infobox_files(title):
    data = get_json({"action": "parse", "page": title, "prop": "wikitext", "section": 0, "redirects": 1})
    text = (data.get("parse") or {}).get("wikitext") or ""
    found = []
    for param in PARAMS:
        m = re.search(r"\|\s*" + param + r"\s*=\s*([^\n|]*)", text, flags=re.I)
        if not m:
            continue
        value = m.group(1)
        value = re.sub(r"^\s*\[\[\s*", "", value)
        value = re.sub(r"^(File|Image):", "", value.strip(), flags=re.I).strip()
        value = value.split("]]")[0].strip()
        if re.search(r"\.(svg|png|jpg|jpeg|webp)$", value, flags=re.I):
            found.append((param, value))
    return found


def wikidata_files(title):
    """Logo (P154) then seal (P158) from the article's Wikidata item."""
    url = "https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode({
        "action": "wbgetentities", "sites": "enwiki", "titles": title,
        "props": "claims", "format": "json", "redirects": "yes",
    })
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    found = []
    for entity in (data.get("entities") or {}).values():
        claims = entity.get("claims") or {}
        for prop, label in (("P154", "wikidata logo"), ("P158", "wikidata seal")):
            for claim in claims.get(prop) or []:
                value = ((claim.get("mainsnak") or {}).get("datavalue") or {}).get("value")
                if isinstance(value, str):
                    found.append((label, value))
    return found


def file_url(filename):
    data = get_json({"action": "query", "titles": "File:" + filename, "prop": "imageinfo", "iiprop": "url|mime|size"})
    pages = (data.get("query") or {}).get("pages") or []
    for page in pages:
        info = (page.get("imageinfo") or [None])[0]
        if info and info.get("url"):
            return info["url"], info.get("mime"), info.get("size")
    return None, None, None


def valid(raw, ext):
    if len(raw) < 64:
        return False
    if ext == ".svg":
        head = raw[:5000].decode("utf-8", errors="ignore").lower()
        return "<svg" in head and "<html" not in head
    if ext == ".png":
        return raw.startswith(b"\x89PNG")
    if ext in (".jpg", ".jpeg"):
        return raw.startswith(b"\xff\xd8")
    if ext == ".webp":
        return raw[:4] == b"RIFF"
    return False


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read(MAX_BYTES + 1)


def main():
    force = None
    if "--force" in sys.argv:
        force = sys.argv[sys.argv.index("--force") + 1]
    replace = set(BAD_LOGOS) if "--replace-bad" in sys.argv else set()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))["colleges"]
    report = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.is_file() else {}
    saved, missed = [], []

    for college in catalog:
        name = college["name"]
        if force and name != force:
            continue
        if replace and name not in replace:
            continue
        if not force and not replace and has_logo(name):
            continue
        title = WIKI_TITLES.get(name, name)
        try:
            candidates = infobox_files(title)
        except Exception as exc:  # noqa: BLE001
            missed.append((name, f"Wikipedia lookup failed: {exc}"))
            continue
        try:
            candidates += wikidata_files(title)
        except Exception as exc:  # noqa: BLE001
            print(f"  wikidata lookup failed for {name}: {exc}")
        done = False
        for param, filename in candidates:
            try:
                url, mime, size = file_url(filename)
                if not url or (size and size > MAX_BYTES):
                    continue
                ext = Path(urllib.parse.urlparse(url).path).suffix.lower()
                if ext == ".jpeg":
                    ext = ".jpg"
                raw = download(url)
                if len(raw) > MAX_BYTES or not valid(raw, ext):
                    continue
                for old in LOGO_DIR.glob(slug(name) + ".*"):
                    if force or replace:
                        old.unlink()
                out = LOGO_DIR / f"{slug(name)}{ext}"
                out.write_bytes(raw)
                report[name] = {"file": out.name, "wikipedia": title, "infobox": param, "source": url}
                saved.append((name, out.name, param))
                print(f"SAVED  {name:42s} -> {out.name}  ({param})")
                done = True
                break
            except Exception as exc:  # noqa: BLE001
                print(f"  retry {name}: {exc}")
            finally:
                time.sleep(0.3)
        if not done:
            missed.append((name, "no usable infobox image"))
            print(f"MISSED {name}")
        time.sleep(0.3)

    REPORT.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nSaved {len(saved)} logos. Missed {len(missed)}.")
    for name, why in missed:
        print(f" - {name}: {why}")


if __name__ == "__main__":
    main()
