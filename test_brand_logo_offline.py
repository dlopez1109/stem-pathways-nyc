"""Offline checks for the S-path logo (December 2026).

Run: python3 -m pytest -q test_brand_logo_offline.py
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
APP = (ROOT / "app.py").read_text(encoding="utf-8")
SEO = (ROOT / "seo.py").read_text(encoding="utf-8")


def test_brand_files_exist_at_the_right_sizes():
    icon = Image.open(ROOT / "assets" / "stem_pathways_favicon.png")
    assert icon.size == (512, 512) and icon.mode == "RGBA"
    og = Image.open(ROOT / "static" / "og-image.png")
    assert og.size == (1200, 630)
    for name in (
        "stem-pathways-mark.svg",
        "stem-pathways-mark-on-dark.svg",
        "stem-pathways-logo.png",
        "stem-pathways-logo-on-dark.png",
        "stem-pathways-icon-512.png",
        "stem-pathways-profile-1024.png",
    ):
        assert (ROOT / "assets" / "brand" / name).exists(), name


def test_logo_is_used_on_the_landing_page_and_in_the_sidebar():
    assert "def sp_logo_html(" in APP
    assert "homepage.top_html(" in APP and "homepage.footer_html(sp_logo_html()" in APP
    assert "sp_logo_html(on_dark=True)" in APP
    assert "family=Space+Grotesk" in APP
    assert "LOGO_V1" in APP
    # The name is a brand, so the language switcher must not translate it.
    assert 'translate="no"' in APP.split("def sp_logo_html(", 1)[1].split("\ndef ", 1)[0]


def test_share_links_point_at_the_new_images():
    assert "/og-image.png?v=2" in SEO
    assert "/sp-icon.png?v=2" in SEO
    assert "440+ careers" in SEO
