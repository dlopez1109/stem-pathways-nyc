"""Search engine and link-preview tags for STEM Pathways NYC.

Streamlit's page starts with the title "Streamlit" and no description, and
the real content only appears after JavaScript runs. Google, iMessage,
Instagram, Discord and other link previews read that first HTML, so they
showed "Streamlit" and no picture. SeoHeadMiddleware rewrites that first
HTML to add a real title, description, share image and a short text summary.

Optional: set GOOGLE_SITE_VERIFICATION in Render to the code from Google
Search Console to verify the site there.
"""

from __future__ import annotations

import html
import json
import os
import re
from pathlib import Path

from starlette.requests import Request
from starlette.responses import FileResponse, PlainTextResponse, Response

SITE_URL = os.environ.get("SITE_URL", "https://stempathwaysnyc.com").rstrip("/")
SITE_NAME = "STEM Pathways NYC"
TITLE = "STEM Pathways NYC | Free STEM Programs, Internships & Scholarships for NYC High School Students"
DESCRIPTION = (
    "Free for NYC high school students: find 170+ STEM programs, internships, "
    "and scholarships, explore 440+ careers and 90+ majors, get matched with "
    "colleges, and track every application deadline in one place."
)
SHARE_TITLE = "STEM Pathways NYC: your pathway to what's next in STEM"
OG_IMAGE_PATH = Path(__file__).resolve().parent / "static" / "og-image.png"
ICON_PATH = Path(__file__).resolve().parent / "assets" / "stem_pathways_favicon.png"
INDEX_PATHS = {"/", "/index.html"}


def head_tags() -> str:
    """Meta tags added to the page head."""

    e = html.escape
    # ?v= changes whenever the image does, so link previews refresh.
    image = f"{SITE_URL}/og-image.png?v=2"
    structured = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE_NAME,
        "url": f"{SITE_URL}/",
        "description": DESCRIPTION,
        "audience": {
            "@type": "EducationalAudience",
            "educationalRole": "student",
            "audienceType": "New York City high school students",
        },
    }
    verification = os.environ.get("GOOGLE_SITE_VERIFICATION", "").strip()
    tags = [
        f"<title>{e(TITLE)}</title>",
        f'<meta name="description" content="{e(DESCRIPTION)}">',
        f'<link rel="canonical" href="{e(SITE_URL)}/">',
        '<meta name="robots" content="index, follow">',
        '<meta name="theme-color" content="#0E7C6F">',
        f'<link rel="icon" type="image/png" href="{e(SITE_URL)}/sp-icon.png?v=2">',
        f'<link rel="apple-touch-icon" href="{e(SITE_URL)}/sp-icon.png?v=2">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{e(SITE_NAME)}">',
        f'<meta property="og:title" content="{e(SHARE_TITLE)}">',
        f'<meta property="og:description" content="{e(DESCRIPTION)}">',
        f'<meta property="og:url" content="{e(SITE_URL)}/">',
        f'<meta property="og:image" content="{e(image)}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="STEM Pathways NYC: your pathway to what\'s next in STEM. 170+ programs and scholarships, 440+ careers, 120+ colleges.">',
        '<meta property="og:locale" content="en_US">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(SHARE_TITLE)}">',
        f'<meta name="twitter:description" content="{e(DESCRIPTION)}">',
        f'<meta name="twitter:image" content="{e(image)}">',
        '<script type="application/ld+json">'
        + json.dumps(structured).replace("<", "\\u003c")
        + "</script>",
    ]
    if verification:
        tags.append(
            f'<meta name="google-site-verification" content="{e(verification)}">'
        )
    return "\n    ".join(tags)


def noscript_summary() -> str:
    """Plain text for crawlers and anyone without JavaScript."""

    return (
        "<noscript><main style=\"font-family:sans-serif;max-width:720px;margin:40px auto;padding:0 20px\">"
        f"<h1>{html.escape(SITE_NAME)}</h1>"
        f"<p>{html.escape(DESCRIPTION)}</p>"
        "<h2>What students can do</h2><ul>"
        "<li>Discover research programs, internships, scholarships, and competitions, labeled free, paid, or costs money.</li>"
        "<li>Find majors and careers that fit their interests, with real salary data.</li>"
        "<li>Get matched with colleges by major, with admissions context and costs.</li>"
        "<li>Track applications, statuses, and deadlines on one calendar.</li>"
        "<li>Use the site in English, Spanish, Chinese, Bengali, or Haitian Creole.</li>"
        "</ul><p>Turn on JavaScript to use STEM Pathways NYC.</p></main></noscript>"
    )


def rewrite_index_html(text: str) -> str:
    """Insert the tags into Streamlit's index.html (safe to run on any HTML)."""

    if 'property="og:title"' in text:
        return text
    tags = head_tags()
    if re.search(r"<title>.*?</title>", text, flags=re.S | re.I):
        text = re.sub(r"<title>.*?</title>", lambda _m: tags, text, count=1, flags=re.S | re.I)
    elif re.search(r"<head[^>]*>", text, flags=re.I):
        text = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + "\n    " + tags, text, count=1, flags=re.I)
    else:
        return text
    if re.search(r"<body[^>]*>", text, flags=re.I):
        text = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + noscript_summary(), text, count=1, flags=re.I)
    return text


class SeoHeadMiddleware:
    """Pure ASGI middleware: rewrites the HTML of the home page only."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if (
            scope.get("type") != "http"
            or scope.get("method") not in ("GET", "HEAD")
            or scope.get("path") not in INDEX_PATHS
        ):
            await self.app(scope, receive, send)
            return

        # Ask for an uncompressed page so the HTML can be edited safely.
        headers = [
            (key, value)
            for key, value in scope.get("headers", [])
            if key.lower() != b"accept-encoding"
        ]
        scope = dict(scope, headers=headers)
        start_message = {}
        chunks = []

        async def capture(message):
            if message["type"] == "http.response.start":
                start_message.update(message)
                return
            if message["type"] == "http.response.body":
                chunks.append(message.get("body", b""))
                if message.get("more_body", False):
                    return
                await finish()
                return
            await send(message)

        async def finish():
            body = b"".join(chunks)
            response_headers = list(start_message.get("headers", []))
            content_type = b""
            encoded = False
            for key, value in response_headers:
                lower = key.lower()
                if lower == b"content-type":
                    content_type = value.lower()
                elif lower == b"content-encoding" and value.strip().lower() not in (b"", b"identity"):
                    encoded = True
            if (
                start_message.get("status") == 200
                and b"text/html" in content_type
                and not encoded
                and body
            ):
                try:
                    body = rewrite_index_html(body.decode("utf-8")).encode("utf-8")
                    response_headers = [
                        (key, value)
                        for key, value in response_headers
                        if key.lower() not in (b"content-length", b"etag")
                    ]
                    response_headers.append((b"content-length", str(len(body)).encode()))
                    start_message["headers"] = response_headers
                except Exception:
                    pass
            await send(start_message)
            await send({"type": "http.response.body", "body": body, "more_body": False})

        await self.app(scope, receive, capture)


async def og_image(request: Request):
    if not OG_IMAGE_PATH.exists():
        return Response(status_code=404)
    return FileResponse(
        OG_IMAGE_PATH,
        media_type="image/png",
        headers={"Cache-Control": "public, max-age=86400"},
    )


async def site_icon(request: Request):
    if not ICON_PATH.exists():
        return Response(status_code=404)
    return FileResponse(
        ICON_PATH,
        media_type="image/png",
        headers={"Cache-Control": "public, max-age=604800"},
    )


async def robots_txt(request: Request):
    return PlainTextResponse(
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /auth/\n"
        "Disallow: /admin\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )


async def sitemap_xml(request: Request):
    return Response(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{SITE_URL}/</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>\n"
        "</urlset>\n",
        media_type="application/xml",
    )
