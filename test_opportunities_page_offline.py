"""Offline tests for the Opportunities page: filters, deadline order and cards.

Run: python3 -m pytest -q test_opportunities_page_offline.py
Does not touch secrets, network, Auth, SQL, or live Streamlit.
"""

from __future__ import annotations

import ast
import calendar
import functools
import html as html_module
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

import homepage
import opportunity_transparency

ROOT = Path(__file__).resolve().parent
SOURCE = (ROOT / "app.py").read_text(encoding="utf-8")
TODAY = date(2026, 12, 24)


class FixedDay(datetime):
    """datetime whose now() is always the test day."""

    day = TODAY

    @classmethod
    def now(cls, tz=None):
        return datetime(cls.day.year, cls.day.month, cls.day.day, 12, tzinfo=tz)


def load_from_app(*names):
    """Run only the named parts of app.py and whatever they use."""

    parts = {}
    for node in ast.parse(SOURCE).body:
        if isinstance(node, ast.FunctionDef):
            parts[node.name] = node
        elif (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and re.match(r"_?[A-Z]", node.targets[0].id)  # constants only
        ):
            parts.setdefault(node.targets[0].id, node)
    needed, waiting = {}, list(names)
    while waiting:
        name = waiting.pop()
        if name in needed or name not in parts:
            continue
        needed[name] = parts[name]
        waiting += [item.id for item in ast.walk(parts[name]) if isinstance(item, ast.Name)]
    space = {
        **vars(opportunity_transparency),
        "re": re,
        "pd": pd,
        "json": json,
        "homepage": homepage,
        "calendar": calendar,
        "functools": functools,
        "html_module": html_module,
        "datetime": FixedDay,
        "timedelta": timedelta,
        "timezone": timezone,
        "ZoneInfo": ZoneInfo,
    }
    body = sorted(needed.values(), key=lambda node: node.lineno)
    exec(compile(ast.Module(body=body, type_ignores=[]), "app.py", "exec"), space)
    return space


APP = load_from_app(
    "OPPORTUNITY_GROUPS",
    "OPPORTUNITY_QUICK_FILTERS",
    "OPPORTUNITY_SEARCH_DEFAULTS",
    "opportunity_quick_filters_on",
    "opportunity_search_with_quick_filters",
    "opportunity_extra_filters",
    "opportunity_passes_search",
    "opportunity_timing",
    "opportunity_order_key",
    "opportunity_group_for_sort",
    "opportunity_countdown_text",
    "opportunity_grades_label",
    "opportunity_blocked_label",
    "opportunity_compact_card_html",
    "opportunity_details_html",
    "opportunity_group_head_html",
    "opportunity_is_in_nyc",
)


def search_with(**changes):
    search = {
        name: list(value) if isinstance(value, list) else value
        for name, value in APP["OPPORTUNITY_SEARCH_DEFAULTS"].items()
    }
    search.update(changes)
    return search


def program(**changes):
    row = {
        "name": "Sample Research Program",
        "organization": "Sample College",
        "opportunity_type": "Research",
        "fields": "Biology;Chemistry",
        "grades": "10;11",
        "age_range": "",
        "cost": "Free",
        "cost_category": "Free",
        "format": "In person — Brooklyn, NYC",
        "boroughs_served": "Bronx;Brooklyn;Manhattan;Queens;Staten Island",
        "application_status": "OPEN NOW",
        "deadline": "January 15, 2027",
        "selectivity": "Highly Competitive",
        "selectivity_stars": 4,
        "acceptance_rate": "~10–20% estimated",
        "url": "https://example.org/program",
        "description": "Work in a lab for six weeks.",
    }
    row.update(changes)
    return row


# --- one-tap filters -------------------------------------------------------

def test_open_to_me_is_the_only_filter_on_at_first():
    assert APP["opportunity_quick_filters_on"](search_with()) == ["open_to_me"]


def test_free_and_stipend_can_be_on_together():
    change = APP["opportunity_search_with_quick_filters"]
    both = change(search_with(), ["open_to_me", "free", "stipend"])
    assert both["cost"] == "Free or pays a stipend"
    assert APP["opportunity_quick_filters_on"](both) == ["open_to_me", "free", "stipend"]
    assert change(both, ["open_to_me", "stipend"])["cost"] == "Pays a stipend"
    assert change(both, ["open_to_me"])["cost"] == "All"


def test_one_tap_filters_leave_the_other_filters_alone():
    change = APP["opportunity_search_with_quick_filters"]
    search = search_with(cost="Costs money", status="Closed", formats=["Hybrid"], grades=["9"])
    changed = change(search, ["open_to_me", "virtual"])
    assert changed["cost"] == "Costs money"
    assert changed["status"] == "Closed"
    assert changed["grades"] == ["9"]
    assert changed["formats"] == ["Hybrid", "Virtual"]
    assert change(changed, ["open_to_me"])["formats"] == ["Hybrid"]


def test_open_to_me_stays_put_when_it_is_not_offered():
    # Without a grade in the profile the button is not shown.
    offered = [name for name in APP["OPPORTUNITY_QUICK_FILTERS"] if name != "open_to_me"]
    changed = APP["opportunity_search_with_quick_filters"](search_with(), ["free"], offered)
    assert changed["open_to_me"] is True
    assert changed["cost"] == "Free"


def test_tags_show_only_filters_without_a_button():
    extra = APP["opportunity_extra_filters"]
    assert extra(search_with(cost="Free", location="NYC only", status="Open", formats=["Virtual"])) == {}
    assert extra(search_with(types=["Internship"], grades=["9", "10"], formats=["Virtual", "Hybrid"])) == {
        "types": "Type: Internship",
        "grades": "Grade: 9, 10",
        "formats": "Format: Hybrid",
    }


# --- which programs match --------------------------------------------------

def test_every_filter_can_turn_a_program_away():
    passes = APP["opportunity_passes_search"]
    assert passes(program(), search_with())
    for changes in (
        {"types": ["Internship"]},
        {"selectivity": ["Extremely Competitive"]},
        {"grades": ["9"]},
        {"cost": "Costs money"},
        {"status": "Closed"},
        {"formats": ["Virtual"]},
        {"keyword": "robotics"},
    ):
        assert not passes(program(), search_with(**changes)), changes
    assert not passes(program(age_range="Ages 16–18"), search_with(age="15"))
    assert passes(program(age_range="See official site"), search_with(age="15"))


def test_search_words_can_come_in_any_order_and_any_field():
    passes = APP["opportunity_passes_search"]
    assert passes(program(), search_with(keyword="college LAB"))
    assert passes(program(), search_with(keyword="chemistry sample"))
    assert not passes(program(), search_with(keyword="sample zebra"))


def test_nyc_only_means_in_the_city_or_for_nyc_students():
    in_nyc = APP["opportunity_is_in_nyc"]
    # Nearly every national program lists the five boroughs, so that is not enough.
    assert not in_nyc(program(format="Residential — Boston University", organization="Boston University"))
    assert not in_nyc(program(format="Online", eligibility_summary="Students worldwide; NYC students are eligible"))
    assert in_nyc(program(format="In person — Columbia University, NYC"))
    assert in_nyc(program(format="In person", location="Hunter College — Manhattan"))
    assert in_nyc(program(format="Hybrid", nyc_school_required="Yes — NYC public high school"))
    assert in_nyc(program(format="Hybrid", eligibility_summary="NYC students in grades 9–12"))
    assert not in_nyc(program(format="In person", boroughs_served="Outside NYC — Rochester, New York"))


def test_virtual_is_about_the_program_not_the_application():
    passes = APP["opportunity_passes_search"]
    virtual = search_with(formats=["Virtual"])
    assert passes(program(format="Online / live virtual"), virtual)
    assert passes(program(format="Online application; mentorship is remote"), virtual)
    assert not passes(program(format="National online application"), virtual)
    assert not passes(program(format="Online exam proctored at school"), virtual)


# --- deadlines -------------------------------------------------------------

def group_of(**changes):
    return APP["opportunity_timing"](program(**changes), TODAY)["group"]


def test_programs_fall_in_the_right_deadline_group():
    assert group_of(deadline="December 24, 2026") == "due_soon"
    assert group_of(deadline="January 23, 2027") == "due_soon"
    assert group_of(deadline="January 24, 2027") == "due_later"
    assert group_of(deadline="Rolling") == "open_no_date"
    assert group_of(deadline="December 23, 2026") == "closed"
    assert group_of(application_status="Opens February 1, 2027", deadline="March 1, 2027") == "not_open"
    known = {key for key, *_ in APP["OPPORTUNITY_GROUPS"]}
    assert {"due_soon", "due_later", "open_no_date", "open", "not_open", "closed"} == known


def test_soonest_first_and_closed_to_me_last():
    rows = [
        (program(name="Later", deadline="February 20, 2027"), False),
        (program(name="Blocked", deadline="December 28, 2026"), True),
        (program(name="Sooner", deadline="January 2, 2027"), False),
    ]
    key = APP["opportunity_order_key"]
    timing = APP["opportunity_timing"]
    ordered = sorted(rows, key=lambda row: key("deadline", row[0], timing(row[0], TODAY), 50, row[1]))
    assert [row[0]["name"] for row in ordered] == ["Sooner", "Later", "Blocked"]


def test_other_orders_do_not_split_open_programs_by_date():
    timing = APP["opportunity_timing"](program(), TODAY)
    assert APP["opportunity_group_for_sort"]("deadline", timing) == "due_soon"
    assert APP["opportunity_group_for_sort"]("match", timing) == "open"
    key = APP["opportunity_order_key"]
    assert key("match", program(), timing, 90) < key("match", program(), timing, 40)
    assert key("selectivity", program(selectivity_stars=5, selectivity="Extremely Competitive"), timing, 0) < key(
        "selectivity", program(), timing, 100
    )


def test_countdown_words():
    words = APP["opportunity_countdown_text"]
    assert [words(0), words(1), words(12)] == ["Due today", "1 day left", "12 days left"]


def test_usaco_shows_the_next_sign_up_date():
    found = re.search(r'"deadline": "(Pre-register by January 2, 2027[^"]+)"', SOURCE)
    assert found
    space = load_from_app("opportunity_timing")
    row = program(deadline=found.group(1))
    try:
        for day, expected in (
            (date(2026, 12, 24), date(2027, 1, 2)),
            (date(2027, 1, 3), date(2027, 1, 23)),
            (date(2027, 1, 24), date(2027, 2, 13)),
        ):
            FixedDay.day = day
            timing = space["opportunity_timing"](row, day)
            assert (timing["deadline"], timing["group"] != "closed") == (expected, True)
    finally:
        FixedDay.day = TODAY


# --- cards -----------------------------------------------------------------

def card(row, **options):
    """A whole row as the student sees it: the facts, then the dates line."""

    timing = APP["opportunity_timing"](row, TODAY)
    return APP["opportunity_compact_card_html"](row, timing, **options) + APP["opportunity_details_html"](
        row, closed=timing["group"] == "closed"
    )


def test_grades_label():
    label = APP["opportunity_grades_label"]
    assert label("9;10;11;12") == "Grades 9–12"
    assert label("11") == "Grade 11"
    assert label("10;12") == "Grades 10, 12"
    assert label("Check official eligibility") == ""


def test_card_shows_the_date_the_days_left_and_the_match():
    html = card(program(), fit_score=85)
    assert ">JAN</span>" in html and ">15</span>" in html
    assert "22 days left" in html
    assert "85% match" in html
    assert "<b>Due:</b> January 15, 2027" in html


def test_due_is_only_used_for_a_due_date():
    assert "<b>Dates:</b> Priority deadline" in card(program(deadline="Priority deadline January 27, 2027"))
    assert "<b>Dates:</b>" in card(program(application_status="CLOSED", deadline="December 1, 2026"))


def test_ranked_card_keeps_its_number_and_countdown():
    html = card(program(), rank=3, core=True)
    assert '<div class="sp-top-rank">3</div>' in html
    assert "22 days left" in html and "Core to this major" in html


def test_a_program_closed_to_the_student_says_why():
    label = APP["opportunity_blocked_label"]
    assert label(program(), {"grade": "ineligible"}, {"grade": "9"}) == "Not open to grade 9"
    assert label(program(age_range="Ages 16+"), {"age": "ineligible"}, {"age": 15}) == "Must be 16 or older"
    html = card(program(), fit_score=85, blocked="Not open to grade 9")
    assert "Not open to grade 9" in html and "% match" not in html


def test_catalog_text_cannot_break_the_page():
    html = card(program(name='<script>alert("x")</script>', url="javascript:alert(1)"))
    html += card(program(description="<img src=x onerror=alert(1)>", grades="<img>", stipend_amount="<img>"))
    assert "<script" not in html and "<img" not in html and "javascript:" not in html


def test_details_are_plain_and_not_repeated():
    fit = {
        "fit_score": 90,
        "score_factors": ["Grade 11 matches listed eligibility (+20)"],
        "unverified": [
            "Confirm age eligibility on the official program website.",
            "Age eligibility is unverified on the program listing",
        ],
        "eligibility_label": "Confirmed match",
    }
    html = APP["opportunity_details_html"](program(location=float("nan")), fit)
    assert "<span>Grade 11 matches listed eligibility</span><b>+20</b>" in html
    assert "Match score: 90%" in html
    assert "Confirm age eligibility" in html and "is unverified on" not in html
    assert ">nan<" not in html.lower()


def test_every_card_class_has_a_style():
    styles = SOURCE[SOURCE.index("OPPORTUNITIES_V2") - 60000 : SOURCE.index("render_global_css(SP_GLOBAL_CSS")]
    styles += (ROOT / "styles" / "redesign.css").read_text(encoding="utf-8")
    html = (
        card(program(), fit_score=85)
        + card(program(), rank=1, core=True)
        + card(program(application_status="CLOSED", deadline="December 1, 2026"), blocked="Not open to grade 9")
        + APP["opportunity_group_head_html"]("due_soon", "Due", "Note", 2)
        + APP["opportunity_group_head_html"]("extreme", "Extremely competitive", "Note", 2, "★★★★★")
    )
    unstyled = {"sp-opp-group-due_soon", "sp-opp-group-extreme", "sp-opp-later", "sp-opp-factors",
                "sp-fact-who", "sp-fact-cost", "sp-fact-stipend", "sp-fact-is-plain", "sp-fact-is-costs"}
    names = {name for value in re.findall(r'class="([^"]+)"', html) for name in value.split()}
    missing = {name for name in names - unstyled if f".{name}" not in styles}
    assert not missing, missing


def test_page_styles_have_no_rule_inside_another_rule():
    """One lost bracket silently switches off every style after it."""

    styles = SOURCE[SOURCE.index("/* OPPORTUNITIES_V2") :]
    styles = styles[: styles.index("</style>")]
    styles = re.sub(r"/\*.*?\*/|url\(\"[^\"]*\"\)", "", styles, flags=re.S)
    open_blocks, text = [], ""
    for letter in styles:
        if letter == "{":
            assert not open_blocks or open_blocks[-1].startswith("@media"), (open_blocks[-1], text[-90:])
            open_blocks.append(text.strip())
            text = ""
        elif letter == "}":
            assert open_blocks, f"stray bracket after {text[-90:]}"
            open_blocks.pop()
            text = ""
        else:
            text += letter
    assert not open_blocks


# --- page rules ------------------------------------------------------------

def page_source():
    return SOURCE[SOURCE.index('elif page == "Opportunities":') : SOURCE.index('elif page == "Deadline Calendar":')]


def test_page_shows_programs_without_a_search_button_first():
    page = page_source()
    assert '"all": render_all_programs_view' in page
    assert "form_submit_button" not in page
    assert "st.header(" not in page


def test_phone_menu_starts_closed_and_closes_after_a_tap():
    assert 'initial_sidebar_state="auto"' in SOURCE
    menu = SOURCE[SOURCE.index("window.__spPhoneMenuBound = true") :][:900]
    assert "innerWidth > 768" in menu and "stSidebarCollapseButton" in menu


def test_streamlit_is_new_enough_for_the_page():
    line = next(
        line
        for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line.lower().startswith("streamlit")
    )
    major, minor = map(int, re.search(r">=\s*(\d+)\.(\d+)", line).groups())
    assert (major, minor) >= (1, 67)
