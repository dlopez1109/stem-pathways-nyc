"""Offline checks for opportunity dates and the 2026-12-20 status review.

Run: python3 -m pytest -q test_opportunity_dates_offline.py
"""

import calendar
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

SOURCE = (Path(__file__).resolve().parent / "app.py").read_text(encoding="utf-8")


def _block(start_marker, end_marker):
    start = SOURCE.index(start_marker)
    end = SOURCE.index(end_marker, start + len(start_marker))
    return SOURCE[start:end]


def _load():
    ns = {
        "pd": pd,
        "re": re,
        "datetime": datetime,
        "ZoneInfo": ZoneInfo,
        "calendar": calendar,
        "opportunity_text": lambda value, *args: "" if value is None else str(value).strip(),
        "_memoize_text_helper": lambda fn, *args, **kwargs: fn,
    }
    exec(_block("\nOPENING_WORDS = re.compile(", "\ndef opportunity_window_status("), ns)
    for name in (
        "deadline_round_already_passed",
        "parse_confirmed_deadline",
        "opportunity_window_status",
    ):
        exec(_block(f"\ndef {name}(", "\ndef "), ns)
    return ns


NS = _load()


def test_exam_and_opening_dates_are_not_deadlines():
    parse = NS["parse_confirmed_deadline"]
    # Only the registration date is a deadline; the exam date is not.
    assert parse(
        "January 14, 2020 (F=ma registration deadline); F=ma exam February 9, 2099"
    ).date().isoformat() == "2020-01-14"
    # An opening date is never read as the deadline.
    assert parse(
        "Applications open November 10, 2098 and are due February 1, 2099"
    ).date().isoformat() == "2099-02-01"
    assert parse("Competition: March 6, 2099") is None
    # A recommendation due date is not the application deadline either.
    assert parse(
        "December 20, 2020 at 11:59 p.m.; recommendation forms are due January 18, 2099"
    ).date().isoformat() == "2020-12-20"
    # But an application that is due during a named session still counts.
    assert parse(
        "Spring session applications are due January 5, 2099"
    ).date().isoformat() == "2099-01-05"


def test_opening_date_from_status():
    opening = NS["opening_date_from_status"]
    assert opening("Opens January 21, 2027").isoformat() == "2027-01-21"
    # A month without a day counts once the month is over.
    assert opening("Opens February 2027").isoformat() == "2027-02-28"
    assert opening("Future Cycle") is None


def test_window_status_follows_opening_dates():
    window = NS["opportunity_window_status"]
    assert window({"application_status": "Opens January 5, 2099", "deadline": "March 1, 2099"}) == "UPCOMING"
    assert window({"application_status": "Opens January 5, 2020", "deadline": "March 1, 2099"}) == "OPEN NOW"
    assert window({"application_status": "Opens January 5, 2020", "deadline": "March 1, 2021"}) == "CLOSED"
    assert window({"application_status": "Closed for 2027", "deadline": "Next cycle in the fall"}) == "CLOSED"


def test_checked_open_rows_carry_no_past_full_dates():
    """Open or opening rows from the 2026-12-20 check must not list an old
    full date that the parser could mistake for the deadline."""

    block = _block("OPPORTUNITY_STATUS_CHECK_2026_12_20 = {", "\n}\n")
    ns = {}
    exec("OPPORTUNITY_STATUS_CHECK_2026_12_20 = {" + block.split("{", 1)[1] + "\n}\n", ns)
    rows = ns["OPPORTUNITY_STATUS_CHECK_2026_12_20"]
    assert len(rows) >= 50
    month = (
        r"(January|February|March|April|May|June|July|August|September|"
        r"October|November|December)\s+\d{1,2},\s+\d{4}"
    )
    check_day = datetime(2026, 12, 20)
    for name, (status, deadline) in rows.items():
        lowered = status.lower()
        if not (lowered.startswith("open") or lowered.startswith("opens")):
            continue
        for match in re.finditer(month, deadline):
            if NS["date_is_not_a_deadline"](deadline[: match.start()]):
                continue
            when = datetime.strptime(match.group(0).replace("  ", " "), "%B %d, %Y")
            assert when >= check_day, f"{name}: old date {match.group(0)} in deadline text"


def test_retired_and_renamed_listings_are_wired_in():
    assert "apply_verified_opportunity_fixes(" in SOURCE
    assert "RETIRED_OPPORTUNITY_NAMES" in SOURCE
    assert 'row["opportunity_name"] = RENAMED_OPPORTUNITIES[saved_name]' in SOURCE
    standout = _block("STANDOUT_OPPORTUNITY_NAMES = frozenset({", "})")
    for retired in (
        "Google Code Next",
        "Jackson Laboratory Summer Student Program",
        "Cold Spring Harbor Laboratory Partners for the Future",
        "Girls Who Code Summer Programs",
    ):
        assert retired not in standout
