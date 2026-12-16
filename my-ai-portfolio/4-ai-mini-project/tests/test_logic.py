"""Unit tests for the attendance formula and data validation (no network needed)."""
from pathlib import Path

import pandas as pd
import pytest

import logic
from logic import (STATUS_NO_CLASSES, STATUS_NOT_RECOVERABLE, STATUS_OK, STATUS_RECOVERABLE,
                   attendance_percent, classes_needed, classify)

SAMPLE = Path(__file__).parent.parent / "data" / "attendance.csv"

# (id, held, attended, remaining, expected_pct, expected_needed, expected_status)
# Every row is worked out by hand: needed x satisfies (attended + x) / (held + x) = 0.75
HAND_CHECKED = [
    # 1: 28/40 = 70%.   (28+8)/(40+8) = 36/48 = 0.75
    ("H1", 40, 28, 20, 70.0, 8, STATUS_RECOVERABLE),
    # 2: 33/45 = 73.33%. (33+3)/(45+3) = 36/48 = 0.75
    ("H2", 45, 33, 15, 73.33, 3, STATUS_RECOVERABLE),
    # 3: 20/40 = 50%.   (20+40)/(40+40) = 60/80 = 0.75, but only 10 classes remain
    ("H3", 40, 20, 10, 50.0, 40, STATUS_NOT_RECOVERABLE),
    # 4: 12/20 = 60%.   (12+12)/(20+12) = 24/32 = 0.75, exactly 12 remain (boundary)
    ("H4", 20, 12, 12, 60.0, 12, STATUS_RECOVERABLE),
    # 5: 25/36 = 69.44%. (25+8)/(36+8) = 33/44 = 0.75; attending all 4 remaining gives 29/40 = 72.5%
    ("H5", 36, 25, 4, 69.44, 8, STATUS_NOT_RECOVERABLE),
]
EDGE_CASES = [
    # 6: exactly 75% -> nothing needed, not at risk
    ("E1_exactly_75", 40, 30, 20, 75.0, 0, STATUS_OK),
    # 7: zero classes held -> undefined %, nothing needed, no crash
    ("E2_zero_held", 0, 0, 40, None, 0, STATUS_NO_CLASSES),
    # 8: just below 75% (72.5%). (29+4)/(40+4) = 33/44 = 0.75
    ("E3_just_below", 40, 29, 20, 72.5, 4, STATUS_RECOVERABLE),
    # 9: 100% attendance
    ("E4_perfect", 30, 30, 10, 100.0, 0, STATUS_OK),
    # 10: attended nothing. (0+12)/(4+12) = 12/16 = 0.75
    ("E5_zero_attended", 4, 0, 20, 0.0, 12, STATUS_RECOVERABLE),
]


@pytest.mark.parametrize("cid,held,att,rem,pct,needed,status", HAND_CHECKED + EDGE_CASES)
def test_formula_hand_checked_and_edge_cases(cid, held, att, rem, pct, needed, status):
    assert attendance_percent(held, att) == pct
    assert classes_needed(held, att) == needed
    assert classify(held, att, rem) == status


def test_needed_is_the_smallest_value_that_reaches_75():
    """Brute force: x reaches 75%, and x-1 does not."""
    for held in range(0, 61):
        for att in range(0, held + 1):
            x = classes_needed(held, att)
            if held == 0:
                assert x == 0
                continue
            assert (att + x) * 100 >= 75 * (held + x)
            if x > 0:
                assert (att + x - 1) * 100 < 75 * (held + x - 1)


def test_recoverable_matches_attending_every_remaining_class():
    for held in range(1, 41):
        for att in range(0, held + 1):
            for rem in (0, 1, 5, 10, 25):
                reaches = (att + rem) * 100 >= 75 * (held + rem)
                status = classify(held, att, rem)
                if att * 100 >= 75 * held:
                    assert status == STATUS_OK
                else:
                    assert (status == STATUS_RECOVERABLE) == reaches


# ---------------- validation ----------------
def test_missing_columns_gives_clear_error():
    with pytest.raises(logic.DataError, match="missing required column"):
        logic.validate_dataframe(pd.DataFrame({"student_id": ["S1"], "marks": [10]}))


def test_empty_dataframe_gives_clear_error():
    with pytest.raises(logic.DataError, match="no data rows"):
        logic.validate_dataframe(pd.DataFrame(columns=logic.REQUIRED_COLUMNS))


def test_attended_more_than_held_is_rejected():
    df = pd.DataFrame([["S1", "A", "Maths", 10, 12, 5]], columns=logic.REQUIRED_COLUMNS)
    with pytest.raises(logic.DataError, match="greater than classes_held"):
        logic.validate_dataframe(df)


def test_non_numeric_value_is_rejected():
    df = pd.DataFrame([["S1", "A", "Maths", "ten", 5, 5]], columns=logic.REQUIRED_COLUMNS)
    with pytest.raises(logic.DataError, match="numbers only"):
        logic.validate_dataframe(df)


def test_sample_csv_is_valid_and_has_the_edge_cases():
    df = logic.validate_dataframe(pd.read_csv(SAMPLE))
    assert len(df) >= 80
    scored = logic.compute_attendance(df)
    assert (scored["attendance_pct"] == 75.0).any()          # a student at exactly 75%
    assert (scored["status"] == STATUS_NO_CLASSES).any()     # a subject with zero classes held
    assert (scored["status"] == STATUS_RECOVERABLE).any()
    assert (scored["status"] == STATUS_NOT_RECOVERABLE).any()
    # no at-risk record may have classes_needed == 0, and OK records always have 0
    risk = logic.at_risk_only(scored)
    assert (risk["classes_needed"] > 0).all()
    assert (scored.loc[scored["status"] == STATUS_OK, "classes_needed"] == 0).all()


def test_section_facts_are_computed_by_pandas():
    scored = logic.compute_attendance(logic.validate_dataframe(pd.read_csv(SAMPLE)))
    for section in scored["section"].unique():
        f = logic.section_facts(scored, section)
        sec = scored[scored["section"] == section]
        risk = sec[sec["status"].isin(logic.AT_RISK_STATUSES)]
        assert f["at_risk_records"] == str(len(risk))
        assert int(f["recoverable"]) + int(f["not_recoverable"]) == len(risk)
