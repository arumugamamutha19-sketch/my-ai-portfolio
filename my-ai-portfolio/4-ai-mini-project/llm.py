"""Groq calls, prompt loading, and checks on the AI's output.

The LLM only writes the words. Every number comes from logic.py, and each
draft is checked to make sure those exact numbers appear in it.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path

import groq

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")  # llama-3.3-70b-versatile was retired by Groq on 16 Aug 2026
PROMPT_VERSION = "v2"
PROMPTS_DIR = Path(__file__).parent / "prompts"

# Facts whose exact values must appear in the AI's message
REQUIRED_FACTS = {
    "student_alert": ["classes_needed", "attendance_pct", "shortfall_pct"],
    "parent_message": ["classes_needed", "attendance_pct", "shortfall_pct"],
    "section_summary": ["at_risk_records", "recoverable", "not_recoverable"],
}

# Supportive tone only - drafts containing these are rejected
BANNED_PHRASES = (
    "detain", "debar", "punish", "penalt", "expel", "disciplinary",
    "strict action", "legal action", "or else", "consequences", "barred",
)


class LLMError(RuntimeError):
    """Raised when the Groq API cannot be used. The message is shown in the UI."""


@dataclass
class Result:
    text: str
    source: str  # "ai" or "template"
    valid: bool
    problems: list = field(default_factory=list)
    attempts: int = 0


# --------------------------------------------------------------------------- #
# Prompts
# --------------------------------------------------------------------------- #
def load_prompt(kind: str, version: str = PROMPT_VERSION) -> str:
    path = PROMPTS_DIR / version / f"{kind}.txt"
    if not path.exists():
        raise LLMError(f"Prompt file not found: {path}")
    return path.read_text(encoding="utf-8")


def load_system_prompt() -> str:
    return (PROMPTS_DIR / "system.txt").read_text(encoding="utf-8")


def render_prompt(kind: str, facts: dict, version: str = PROMPT_VERSION) -> str:
    return load_prompt(kind, version).format(**facts)


# --------------------------------------------------------------------------- #
# Output checks
# --------------------------------------------------------------------------- #
def _variants(value: str) -> list:
    out = [value]
    if value.endswith(".0"):
        out.append(value[:-2])  # "70.0" may be written as "70"
    return out


def contains_number(text: str, value: str) -> bool:
    """True if `value` appears as a whole number (so '8' does not match '80' or '1.8')."""
    for v in _variants(value):
        if re.search(rf"(?<![\d.]){re.escape(v)}(?!\d|\.\d)", text):
            return True
    return False


def check_output(text: str, required: dict) -> list:
    """Return a list of problems (empty list = the draft is acceptable)."""
    problems = []
    if not text or len(text.strip()) < 40:
        return ["The AI returned an empty or very short message."]
    for name, value in required.items():
        if not contains_number(text, value):
            problems.append(f"missing the exact value {value} ({name})")
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            problems.append(f"unsupportive wording ('{phrase}')")
    if re.search(r"\[[^\]]+\]", text):
        problems.append("contains a [placeholder]")
    if re.search(r"\S+@\S+|\b\d{10}\b", text):
        problems.append("contains contact details")
    return problems


# --------------------------------------------------------------------------- #
# Groq call
# --------------------------------------------------------------------------- #
def call_groq(api_key: str, system: str, user: str, temperature: float = 0.3) -> str:
    if not api_key:
        raise LLMError("GROQ_API_KEY is not set. Add it to Streamlit secrets or a .env file.")
    try:
        client = groq.Groq(api_key=api_key)
        resp = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            temperature=temperature,
            max_tokens=1500,  # gpt-oss is a reasoning model: leave room for its thinking
        )
    except groq.AuthenticationError:
        raise LLMError("Groq rejected the API key. Check GROQ_API_KEY.") from None
    except groq.RateLimitError:
        raise LLMError("Groq rate limit reached. Wait a minute and try again.") from None
    except groq.APIConnectionError:
        raise LLMError("Could not reach the Groq API. Check the internet connection and try again.") from None
    except groq.APIStatusError as e:
        raise LLMError(f"Groq API error (status {e.status_code}). Please try again.") from None
    except groq.APIError:
        raise LLMError("The Groq API returned an error. Please try again.") from None
    except Exception as e:  # noqa: BLE001 - last resort so the UI never shows a stack trace
        raise LLMError(f"Unexpected error while calling Groq ({type(e).__name__}).") from None

    content = resp.choices[0].message.content if resp.choices else ""
    return (content or "").strip()


# --------------------------------------------------------------------------- #
# Deterministic fallback (used only if the AI draft keeps failing the checks)
# --------------------------------------------------------------------------- #
def template_message(kind: str, f: dict) -> str:
    if kind in ("student_alert", "parent_message"):
        if f["status"] == "Recoverable":
            path = (
                f"If attendance is regular from now on, attending the next {f['classes_needed']} classes "
                f"in a row will bring it back to {f['target_pct']}%. There are {f['remaining_classes']} "
                "classes left this semester, so there is time to recover."
            )
        else:
            path = (
                f"Reaching {f['target_pct']}% would need {f['classes_needed']} more classes in a row, but only "
                f"{f['remaining_classes']} remain. Attending all of them gives {f['max_possible_pct']}%. "
                "Please meet the class advisor so that support options can be discussed."
            )
        if kind == "student_alert":
            return (
                f"Dear Student ({f['student_id']}),\n\n"
                f"Your attendance in {f['subject']} is {f['attendance_pct']}%, which is "
                f"{f['shortfall_pct']} percentage points below the required {f['target_pct']}%. {path}\n\n"
                "We are here to help, so please reach out if anything is making it hard to attend.\n\n"
                "Class Advisor"
            )
        return (
            "Dear Parent/Guardian,\n\n"
            f"We are writing about the attendance of your ward (Student ID {f['student_id']}) in {f['subject']}. "
            f"The current attendance is {f['attendance_pct']}%, which is {f['shortfall_pct']} percentage points "
            f"below the required {f['target_pct']}%. {path}\n\n"
            "Your encouragement at home will be a great help. Please feel free to contact the class advisor.\n\n"
            "Yours sincerely,\nClass Advisor"
        )
    return (
        f"Section {f['section']}: {f['total_records']} subject records for {f['students']} students; "
        f"average attendance {f['avg_pct']}%. {f['at_risk_records']} records "
        f"({f['students_at_risk']} students) are below {f['target_pct']}%: {f['recoverable']} recoverable and "
        f"{f['not_recoverable']} not recoverable. At-risk records by subject: {f['subject_breakdown']}. "
        "Suggested next steps: contact the recoverable students first with a clear recovery plan, and meet "
        "the not-recoverable students individually to discuss support."
    )


# --------------------------------------------------------------------------- #
# Public entry point
# --------------------------------------------------------------------------- #
def generate_message(
    kind: str,
    facts: dict,
    api_key: str,
    version: str = PROMPT_VERSION,
    max_attempts: int = 2,
    allow_fallback: bool = True,
) -> Result:
    required = {name: facts[name] for name in REQUIRED_FACTS[kind]}
    system = load_system_prompt()
    prompt = render_prompt(kind, facts, version)

    problems, text = [], ""
    for attempt in range(1, max_attempts + 1):
        user = prompt
        if problems:
            user += (
                "\n\nYour previous draft had these problems: " + "; ".join(problems)
                + ". Rewrite it, fixing them. Copy the numbers exactly as given."
            )
        text = call_groq(api_key, system, user)
        problems = check_output(text, required)
        if not problems:
            return Result(text, "ai", True, [], attempt)

    if allow_fallback:
        return Result(template_message(kind, facts), "template", True, problems, max_attempts)
    return Result(text, "ai", False, problems, max_attempts)
