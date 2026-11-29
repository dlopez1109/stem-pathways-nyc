"""Download the bachelor's programs each catalog college offers.

Source: U.S. Department of Education College Scorecard API (field-of-study data,
4-digit CIP codes). Reads the colleges in data/college_catalog.json and writes
data/college_programs.json.

Run from the project folder:
    python3 scripts/build_major_programs.py

Uses the public DEMO_KEY by default. If you get a rate-limit error, get a free key
at https://api.data.gov/signup/ and run:
    SCORECARD_API_KEY=your_key python3 scripts/build_major_programs.py
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

API = "https://api.data.gov/ed/collegescorecard/v1/schools.json"
API_KEY = os.environ.get("SCORECARD_API_KEY", "DEMO_KEY")
ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data" / "college_catalog.json"
OUT = ROOT / "data" / "college_programs.json"
BATCH = 10
BACHELORS = 3  # Scorecard credential level 3 = bachelor's degree


def fetch(ids):
    params = {
        "api_key": API_KEY,
        "id": ",".join(str(i) for i in ids),
        "fields": "id,school.name,latest.programs.cip_4_digit",
        "per_page": 100,
    }
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code == 429:
                print("  Rate limited. Get a free key at https://api.data.gov/signup/ "
                      "and rerun with SCORECARD_API_KEY=your_key")
                sys.exit(1)
            if attempt == 3:
                raise
        except urllib.error.URLError:
            if attempt == 3:
                raise
        time.sleep(3 * (attempt + 1))
    return {}


def pick(obj, *path):
    for key in path:
        if not isinstance(obj, dict):
            return None
        obj = obj.get(key)
    return obj


def first_number(*values):
    for v in values:
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return v
    return None


def program_row(p):
    level = first_number(pick(p, "credential", "level"), p.get("credential.level"))
    if level != BACHELORS:
        return None
    code = str(p.get("code") or "").strip()
    title = str(p.get("title") or "").strip().rstrip(".")
    if not code or not title:
        return None
    graduates = first_number(
        pick(p, "counts", "ipeds_awards2"),
        pick(p, "counts", "ipeds_awards1"),
        p.get("counts.ipeds_awards2"),
        p.get("counts.ipeds_awards1"),
    )
    earnings = first_number(
        pick(p, "earnings", "4_yr", "overall_median_earnings"),
        pick(p, "earnings", "3_yr", "overall_median_earnings"),
        pick(p, "earnings", "1_yr", "overall_median_earnings"),
        pick(p, "earnings", "highest", "3_yr", "overall_median_earnings"),
        pick(p, "earnings", "highest", "2_yr", "overall_median_earnings"),
    )
    return {
        "cip": code.zfill(4),
        "title": title,
        "graduates_per_year": graduates,
        "median_earnings": earnings,
    }


def main():
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))["colleges"]
    ids = [c["unitid"] for c in catalog if c.get("unitid")]
    names = {c["unitid"]: c["name"] for c in catalog if c.get("unitid")}
    print(f"Fetching bachelor's programs for {len(ids)} colleges from College Scorecard...")

    colleges, sample_keys = {}, None
    for start in range(0, len(ids), BATCH):
        batch = ids[start:start + BATCH]
        data = fetch(batch)
        for row in data.get("results") or []:
            uid = row.get("id")
            programs = row.get("latest.programs.cip_4_digit")
            if programs is None:
                programs = pick(row, "latest", "programs", "cip_4_digit")
            programs = programs or []
            if programs and sample_keys is None:
                sample_keys = sorted(programs[0].keys())
            rows = {}
            for p in programs:
                r = program_row(p)
                if r:
                    # one row per CIP code; keep the larger graduate count
                    old = rows.get(r["cip"])
                    if not old or (r["graduates_per_year"] or 0) > (old["graduates_per_year"] or 0):
                        rows[r["cip"]] = r
            colleges[str(uid)] = {
                "name": names.get(uid, row.get("school.name")),
                "programs": sorted(rows.values(), key=lambda r: r["cip"]),
            }
        print(f"  {min(start + BATCH, len(ids))}/{len(ids)} colleges")
        time.sleep(1)

    missing = [names[i] for i in ids if str(i) not in colleges]
    payload = {
        "source": "U.S. Department of Education College Scorecard API, field of study (4-digit CIP)",
        "source_url": "https://collegescorecard.ed.gov/data/",
        "credential": "Bachelor's degree (credential level 3)",
        "downloaded": date.today().isoformat(),
        "program_keys_seen": sample_keys,
        "colleges": colleges,
    }
    OUT.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    total = sum(len(c["programs"]) for c in colleges.values())
    print(f"Saved {OUT.relative_to(ROOT)}: {len(colleges)} colleges, {total} bachelor's programs.")
    if missing:
        print("No data returned for:", ", ".join(missing))


if __name__ == "__main__":
    main()
