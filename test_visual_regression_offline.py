"""Source-level guards for the opportunity/sidebar visual regression."""

from pathlib import Path


SOURCE = Path(__file__).with_name("app.py").read_text(encoding="utf-8")


def main():
    accessibility = SOURCE[SOURCE.index('<style id="sp-accessibility-v1">'):]
    broken = (
        'html body .stApp [data-testid="stSidebar"] button,\n'
        'html body .stApp [data-testid="stSidebar"] button * {'
    )
    assert broken not in accessibility, "nested sidebar nodes still receive 44px height"
    assert "background-color: #FFFFFF !important" in accessibility

    # Opportunities page: old site-wide rules used to push cards out of the
    # column and turn their text pale blue, so these must stay in place.
    page = SOURCE[SOURCE.index("/* OPPORTUNITIES_V2"):]
    page = page[: page.index("render_global_css(SP_GLOBAL_CSS)")]
    assert page.count("{") == page.count("}"), "unbalanced braces in the page styles"
    assert "overflow-x: clip" in page
    assert '[class*="st-key-opp_card_"]' in page
    assert "grid-template-columns: repeat(2, minmax(0, 1fr))" in page
    for name in ("sp-opp-count strong", "sp-opp-details-body .sp-opp-desc", "sp-opp-facts dd"):
        rule = page[page.index(f".{name} {{"):].split("}", 1)[0]
        assert "color: #" in rule and "-webkit-text-fill-color: #" in rule, name
    print("PASS: opportunity layout, card contrast, and sidebar sizing guards")


if __name__ == "__main__":
    main()
