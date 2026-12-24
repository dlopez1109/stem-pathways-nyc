"""Offline checks for how age notes are read (December 2026).

"Grades 9–12" used to be read as ages 9 to 12, so open programs were marked
"Ineligible" for most students.

Run: python3 -m pytest -q test_age_rules_offline.py
"""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = (ROOT / "app.py").read_text(encoding="utf-8")


def _load():
    start = SOURCE.index("# Numbers in an age note that are not ages")
    end = SOURCE.index("def evaluate_opportunity_profile_eligibility(", start)
    ns = {"re": re}
    exec(SOURCE[start:end], ns)
    return ns


NS = _load()
check = NS["opportunity_age_eligibility"]


def _age_notes():
    notes = set(re.findall(r'"age_range":\s*"([^"]+)"', SOURCE))
    with open(ROOT / "data" / "opportunities.csv", encoding="utf-8") as handle:
        notes.update(row["age_range"] for row in csv.DictReader(handle) if row.get("age_range"))
    return notes


def test_grade_ranges_are_never_read_as_ages():
    for note in (
        "Grades 9–12",
        "Grades 10-11",
        "Division C: grades 9–12",
        "Students entering grades 9–11",
        "Entering 10th, 11th, or 12th grade",
        "K–12 through a GLOBE school or community program",
        "Rochester-area high school juniors entering grade 12",
        "New York State residents in grades 8–12 for the 2026–27 academic year",
        "Primarily grades 11–12, with limited opportunities for eligible 10th graders",
        "Must first qualify from AMC 10 or AMC 12 under MAA age/grade rules",
    ):
        for age in range(13, 20):
            assert check(note, age) == "confirm", (note, age)


def test_a_minimum_age_means_that_age_or_older():
    for note, youngest in (
        ("Minimum age 14; some research groups require 18+", 14),
        ("At least 13 years old; NYC high school students", 13),
        ("At least 14; some sites require age 15 or 16", 14),
        ("Age 15+; 16+ for wet lab", 15),
        ("16+ at time of application", 16),
        ("13 and older (under 18 needs parent consent)", 13),
    ):
        assert check(note, youngest - 1) == "ineligible", note
        for age in range(youngest, 20):
            assert check(note, age) == "eligible", (note, age)


def test_a_student_who_turns_the_age_before_the_start_should_check():
    for note in (
        "16+ by program start",
        "16 years old by May 1 of the program year",
        "Must be at least 16 years old on the first day of the accepted course session",
        "Ages 16–18 by July 19, 2027 (first day of Session III)",
    ):
        assert check(note, 14) == "ineligible", note
        assert check(note, 15) == "confirm", note
        assert check(note, 16) == "eligible", note


def test_ranges_and_upper_limits():
    assert [check("Ages 14–18", age) for age in (13, 14, 18, 19)] == [
        "ineligible", "eligible", "eligible", "ineligible",
    ]
    note = "Grades 9–12 or equivalent and not yet age 20 on or before May 1 preceding ISEF"
    assert check(note, 19) == "eligible" and check(note, 20) == "ineligible"
    note = "Grade 10 or below and under 17.5 years old on contest day"
    assert [check(note, age) for age in (16, 17, 18)] == ["eligible", "confirm", "ineligible"]
    note = "U.S. Physics Team camp requires students not exceed age 20 by June 30"
    assert check(note, 16) == "eligible" and check(note, 21) == "ineligible"
    # Housing rules cover some students only.
    note = "Residential students must meet published age rules (at least 15 and under 18)"
    assert check(note, 14) == "confirm"


def test_unknown_ages_and_notes_are_never_a_hard_no():
    for note in (None, "", "nan", "Varies by project — check official eligibility"):
        assert check(note, 16) == "confirm"
    for age in (None, "", "Any age"):
        assert check("16+", age) == "confirm"
    assert check("16+", "19+") == "eligible"


def test_no_listing_turns_away_a_student_because_of_its_grades():
    """Every age note in the catalog: a hard no needs a real age limit."""

    notes = _age_notes()
    assert len(notes) > 100
    for note in notes:
        youngest, oldest, _partial, _later = NS["opportunity_age_rule"](note)
        if youngest is not None:
            assert 8 <= youngest <= 18, note
        if oldest is not None:
            assert 17 <= oldest <= 24, note


def test_the_age_filter_uses_the_same_rule():
    start = SOURCE.index("def opportunity_passes_search(")
    body = SOURCE[start:SOURCE.index("\n\n\n", start)]
    assert 'opportunity_age_eligibility(opportunity.get("age_range", ""), search["age"])' in body
    assert "re.search" not in body
