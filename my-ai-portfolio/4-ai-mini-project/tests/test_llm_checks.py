"""Tests for the checks on AI output and the fallback template (no network needed)."""
from pathlib import Path

import pandas as pd
import pytest

import llm
import logic

SAMPLE = Path(__file__).parent.parent / "data" / "attendance.csv"


def test_exact_number_must_appear():
    assert llm.contains_number("You need to attend the next 8 classes.", "8")
    assert not llm.contains_number("You need to attend the next 12 classes.", "8")


def test_number_is_not_matched_inside_a_bigger_number():
    assert not llm.contains_number("Attend 80 classes.", "8")
    assert not llm.contains_number("Attendance is 1.8 percent.", "8")
    assert not llm.contains_number("Attend 8.5 classes.", "8")


def test_trailing_point_zero_may_be_written_without_decimal():
    assert llm.contains_number("Your attendance is 70% now.", "70.0")
    assert llm.contains_number("Your attendance is 70.0% now.", "70.0")


def test_threatening_wording_is_rejected():
    text = "Your attendance is 70.0%, 5.0 points short; you need 8 classes. You may be detained from exams."
    problems = llm.check_output(text, {"classes_needed": "8", "attendance_pct": "70.0", "shortfall_pct": "5.0"})
    assert any("detain" in p for p in problems)


def test_placeholder_and_contact_details_are_rejected():
    base = "Your attendance is 70.0%, 5.0 points short; you need 8 classes to recover this semester. "
    req = {"classes_needed": "8", "attendance_pct": "70.0", "shortfall_pct": "5.0"}
    assert llm.check_output(base + "Hello [Student Name]", req)
    assert llm.check_output(base + "Call 9876543210", req)
    assert not llm.check_output(base + "We are happy to help.", req)


def test_empty_ai_output_is_rejected():
    assert llm.check_output("", {"classes_needed": "8"})


def test_fallback_templates_pass_their_own_checks_for_every_at_risk_row():
    scored = logic.compute_attendance(logic.validate_dataframe(pd.read_csv(SAMPLE)))
    for _, row in logic.at_risk_only(scored).iterrows():
        facts = logic.row_facts(row)
        for kind in ("student_alert", "parent_message"):
            text = llm.template_message(kind, facts)
            required = {k: facts[k] for k in llm.REQUIRED_FACTS[kind]}
            assert llm.check_output(text, required) == [], (row["student_id"], kind)


def test_fallback_summary_passes_check():
    scored = logic.compute_attendance(logic.validate_dataframe(pd.read_csv(SAMPLE)))
    for section in scored["section"].unique():
        facts = logic.section_facts(scored, section)
        text = llm.template_message("section_summary", facts)
        required = {k: facts[k] for k in llm.REQUIRED_FACTS["section_summary"]}
        assert llm.check_output(text, required) == []


@pytest.mark.parametrize("version", ["v1", "v2"])
@pytest.mark.parametrize("kind", ["student_alert", "parent_message", "section_summary"])
def test_every_prompt_renders_with_the_facts(version, kind):
    scored = logic.compute_attendance(logic.validate_dataframe(pd.read_csv(SAMPLE)))
    risk = logic.at_risk_only(scored)
    facts = logic.section_facts(scored, "A") if kind == "section_summary" else logic.row_facts(risk.iloc[0])
    prompt = llm.render_prompt(kind, facts, version)
    assert "{" not in prompt  # no unfilled placeholder


def test_prompts_never_contain_the_whole_csv_or_contact_details():
    scored = logic.compute_attendance(logic.validate_dataframe(pd.read_csv(SAMPLE)))
    facts = logic.row_facts(logic.at_risk_only(scored).iloc[0])
    prompt = llm.render_prompt("parent_message", facts)
    assert prompt.count("\n") < 40          # one record, not a CSV dump
    assert "@" not in prompt and "phone" not in prompt.lower()
