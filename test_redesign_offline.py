"""Offline tests for the December 2026 redesign: facts, homepage and styles.

Run: python3 -m pytest -q test_redesign_offline.py
Does not touch secrets, network, Auth, SQL, or live Streamlit.
"""

from __future__ import annotations

import json
import re

import pandas as pd

import homepage
import i18n
import site_style
from test_opportunities_page_offline import ROOT, SOURCE, TODAY, load_from_app, program

APP = load_from_app(
    "opportunity_cost_fact",
    "opportunity_stipend_fact",
    "opportunity_who_fact",
    "opportunity_facts_html",
    "homepage_finder_rows",
    "homepage_deadline_months",
    "homepage_tracked_program",
)

# Every color the site used before the redesign that the new styles may use.
PALETTE = {
    "#018FC7",  # the primary blue
    "#0B1F1C", "#0E3B43", "#24403B", "#334155", "#52645F", "#5B6B70", "#5F6E82",
    "#0B6358", "#0E7C6F", "#14B8A6", "#5EEAD4", "#9CCBC3", "#C6EDE3", "#D4F0EA", "#E3F1EE",
    "#CFE3DF", "#DCE8E5", "#E8F0EE", "#F4F8F7", "#F4FAF8", "#F8FBFA", "#FFFFFF",
    "#BE123C", "#B45309", "#1D4ED8",  # due soon, due this month, opens later
    "#15803D", "#DCFCE7", "#92400E", "#FEF3C7", "#5B21B6", "#EDE9FE",  # free, stipend, match
    "#F59E0B", "#E2E8F0",  # stars
}


def same(text, **values):
    return homepage.html.escape(i18n.translate(text, "en", **values))


# --- facts a student compares ----------------------------------------------

def test_cost_is_short_and_true():
    cost = APP["opportunity_cost_fact"]
    assert cost(program()) == ("Free", "free", "")
    assert cost(program(cost="$1200", cost_category="Costs money"))[:2] == ("$1,200", "costs")
    aided = program(cost="$7,500", cost_category="Costs money", financial_aid="Need-based financial aid is available")
    assert cost(aided) == ("$7,500", "costs", "Aid available")
    assert cost(program(cost="", cost_category=""))[:2] == ("Not listed", "unknown")


def test_stipend_says_the_amount_or_that_there_is_none():
    stipend = APP["opportunity_stipend_fact"]
    paid = program(stipend="Yes", paid_status="Paid", stipend_amount="$1,575 stipend")
    assert stipend(paid) == ("$1,575", "stipend", "")
    assert stipend(program(paid_status="Not paid"))[0] == "None"
    assert stipend(program())[0] == "Not listed"


def test_a_stipend_award_counts_as_paid():
    row = program(cost="Free", paid_status="Paid — research award/stipend at the end of the program")
    assert APP["opportunity_stipend_fact"](row) == ("Paid", "stipend", "Amount not posted")


def test_who_can_apply_starts_with_grades_and_adds_limits():
    who = APP["opportunity_who_fact"]
    assert who(program()) == ("Grades 10–11", "")
    assert who(program(grades="11;12", age_range="Ages 16+", nyc_residency_required="Yes")) == (
        "Grades 11–12", "Age 16+, NYC only",
    )
    assert who(program(grades="Check official eligibility"))[0] == "See official site"


def test_facts_keep_the_same_order_and_say_when_a_student_cannot_apply():
    html = APP["opportunity_facts_html"](program(), "Not open to grade 9")
    assert re.findall(r"<dt>([^<]+)</dt>", html) == ["Who can apply", "Cost", "Stipend"]
    assert "sp-fact-is-blocked" in html and "Not open to grade 9" in html


# --- homepage finder -------------------------------------------------------

def finder_rows():
    return APP["homepage_finder_rows"](
        pd.DataFrame(
            [
                program(name="Later", deadline="March 5, 2027"),
                program(name="Soon", deadline="December 28, 2026", format="Online", grades="9;12"),
                program(name="Shut", application_status="CLOSED", deadline="December 1, 2026"),
                program(name="Pays", deadline="January 20, 2027", paid_status="Paid", stipend_amount="$2,000"),
                program(name="Charges", deadline="January 25, 2027", cost="$900", cost_category="Costs money"),
                program(name="<b>Odd</b> & </script>", deadline="Rolling"),
            ]
        ),
        TODAY,
    )


def test_homepage_lists_every_program_soonest_first():
    rows = finder_rows()
    assert [row["name"] for row in rows][:4] == ["Soon", "Pays", "Charges", "Later"]
    assert rows[-1]["name"] == "Shut" and len(rows) == 6


def test_homepage_filters_carry_the_same_answers_as_the_app():
    rows = {row["name"]: row for row in finder_rows()}
    assert rows["Soon"]["flags"] & homepage.FLAG_VIRTUAL and not rows["Later"]["flags"] & homepage.FLAG_VIRTUAL
    assert rows["Pays"]["flags"] & homepage.FLAG_STIPEND and not rows["Charges"]["flags"] & homepage.FLAG_FREE
    assert not rows["Shut"]["flags"] & homepage.FLAG_OPEN
    assert rows["Soon"]["grades"] == 0b1001 and rows["Later"]["grades"] == 0b0110


def test_homepage_text_is_safe_and_complete():
    rows = finder_rows()
    page = homepage.top_html(rows, "<div>logo</div>", same)
    assert page.count('<li class="sp-opp-card">') == homepage.ROWS_SHOWN
    assert "<b>Odd</b>" not in page
    script = homepage.finder_script(rows)
    assert script.count("</script>") == 1 and "\\u003cb>Odd" in script
    data = json.loads(re.search(r"var DATA = (\[.*?\]), SHOW", script).group(1))
    assert len(data) == len(rows)


def test_homepage_demos_use_the_same_deadlines():
    rows = finder_rows()
    months = APP["homepage_deadline_months"](rows)
    assert months == [("December", ["soon"]), ("January", ["month", "later"]), ("March", ["later"])]
    assert APP["homepage_tracked_program"](rows) == {"name": "Pays", "when": "Due January 20"}


def test_homepage_has_no_founder_story_or_email():
    page = (ROOT / "homepage.py").read_text(encoding="utf-8")
    assert "@" not in re.sub(r"@(?:media|keyframes|lru_cache)", "", page)
    assert "founder" not in page.lower() and "Why STEM Pathways NYC exists" not in SOURCE


def test_every_homepage_sentence_is_translated():
    said = []

    def note(text, **values):
        said.append(text)
        return same(text, **values)

    counts = {"colleges": "120+", "careers": "440+", "majors": "90+"}
    homepage.top_html(finder_rows(), "", note)
    homepage.below_html(
        finder_rows(), counts, [("January", ["soon", "month", "later"])], {"name": "A", "when": "Due January 20"},
        ("Biology", [("Biologist", 90000)]), [("CCNY", 60.0, 3776)], note,
    )
    homepage.account_html(note)
    homepage.footer_html("", note)
    missing = sorted({text for text in said if text not in i18n.STRINGS})
    assert len(said) > 60 and not missing, missing


# --- styles ----------------------------------------------------------------

def test_the_redesign_adds_no_new_color():
    text = site_style.STYLE_PATH.read_text(encoding="utf-8") + (ROOT / "homepage.py").read_text(encoding="utf-8")
    used = {f"#{code.upper()}" for code in re.findall(r"(?:#|%23)([0-9A-Fa-f]{6})\b", text)}
    assert used <= PALETTE, sorted(used - PALETTE)
    known = {tuple(int(color[i : i + 2], 16) for i in (1, 3, 5)) for color in PALETTE}
    for red, green, blue in re.findall(r"rgba\((\d+), (\d+), (\d+),", text):
        assert (int(red), int(green), int(blue)) in known, (red, green, blue)


def test_styles_are_made_strong_without_breaking_animations():
    css = site_style.strengthen(
        ".a { color: red; --x: 1; background: url(\"a;b\"); } @keyframes k { to { opacity: 1; } } .sp-js .a { opacity: 0; }"
    )
    assert "color: red !important;" in css and "--x: 1;" in css
    assert 'url("a;b") !important' in css
    assert "opacity: 1;" in css and "opacity: 0;" in css


def test_style_sheet_brackets_match():
    css = site_style.redesign_css()
    plain = re.sub(r"\"[^\"]*\"", "", css)
    assert css.lstrip().startswith("@layer sp-redesign {") and plain.count("{") == plain.count("}")
    assert "render_global_css(SP_GLOBAL_CSS + site_style.redesign_css())" in SOURCE


def test_keep_me_signed_in_starts_checked_every_time():
    """Setting it through session_state left it off after switching tabs."""

    box = SOURCE[SOURCE.index('"Keep me signed in for 30 days."') :][:140]
    assert "value=True" in box and 'st.session_state["email_keep_signed_in"]' not in SOURCE
