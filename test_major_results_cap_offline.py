"""Offline source contracts for compact multi-major recommendation results."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = (ROOT / "app.py").read_text(encoding="utf-8")


def require(fragment, message):
    if fragment not in SOURCE:
        raise AssertionError(message)


require("selected = selected[:3]", "results are not capped at three")
require("if len(selected) >= 3:", "results are not capped at three")
require("major_family_key(item[0])", "near-duplicate majors are not skipped")
require("for match_field, _match_score in top_matches[:3]:", "careers do not cover each displayed match")
require("pick_tiered_careers(", "careers are not picked across education levels")
require("count=6,", "each major does not show six careers")
require("seen_careers = set()", "career cards are not deduplicated")

if "strong[:5]" in SOURCE or "top_matches[3:5]" in SOURCE:
    raise AssertionError("legacy five-result rendering is still present")

print("PASS: potential majors capped at 3 with compact multi-major careers")
