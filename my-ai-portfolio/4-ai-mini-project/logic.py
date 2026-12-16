"""Attendance calculations.

Everything here is plain Python / pandas. The LLM never calculates anything:
the numbers quoted in every message come from this module.
"""
from __future__ import annotations

import pandas as pd

TARGET_PERCENT = 75  # required attendance (whole number)

REQUIRED_COLUMNS = [
    "student_id",
    "section",
    "subject",
    "classes_held",
    "classes_attended",
    "remaining_classes",
]
TEXT_COLUMNS = ["student_id", "section", "subject"]
NUMERIC_COLUMNS = ["classes_held", "classes_attended", "remaining_classes"]

STATUS_OK = "OK"
STATUS_NO_CLASSES = "No classes held"
STATUS_RECOVERABLE = "Recoverable"
STATUS_NOT_RECOVERABLE = "Not recoverable"
AT_RISK_STATUSES = (STATUS_RECOVERABLE, STATUS_NOT_RECOVERABLE)


class DataError(ValueError):
    """Raised for a wrong, empty or inconsistent CSV. The message is shown in the UI."""


# --------------------------------------------------------------------------- #
# Core formulas
# --------------------------------------------------------------------------- #
def attendance_percent(held: int, attended: int):
    """Attendance % rounded to 2 decimals, or None when no classes were held."""
    if held <= 0:
        return None
    return round(int(attended) * 100 / int(held), 2)


def classes_needed(held: int, attended: int, target: int = TARGET_PERCENT) -> int:
    """Smallest number of *consecutive classes attended from now on* needed to reach `target`%.

    We need the smallest integer x >= 0 with
        (attended + x) / (held + x) >= target / 100
    =>  100*(attended + x) >= target*(held + x)
    =>  x * (100 - target) >= target*held - 100*attended
    =>  x = ceil((target*held - 100*attended) / (100 - target))

    For target = 75 this is simply  x = 3*held - 4*attended  (never below 0).
    Integer arithmetic only, so there are no floating point surprises.
    """
    if not 0 < target < 100:
        raise ValueError("target must be between 1 and 99")
    held, attended = int(held), int(attended)
    if held <= 0:
        return 0
    numerator = target * held - 100 * attended
    if numerator <= 0:
        return 0
    return -(-numerator // (100 - target))  # ceiling division


def max_possible_percent(held: int, attended: int, remaining: int):
    """Best possible final attendance % if the student attends every remaining class."""
    total = int(held) + int(remaining)
    if total <= 0:
        return None
    return round((int(attended) + int(remaining)) * 100 / total, 2)


def classify(held: int, attended: int, remaining: int, target: int = TARGET_PERCENT) -> str:
    """Return the status label for one attendance record."""
    held, attended, remaining = int(held), int(attended), int(remaining)
    if held <= 0:
        return STATUS_NO_CLASSES
    if attended * 100 >= target * held:  # exact integer comparison (75.0% counts as OK)
        return STATUS_OK
    if classes_needed(held, attended, target) <= remaining:
        return STATUS_RECOVERABLE
    return STATUS_NOT_RECOVERABLE


# --------------------------------------------------------------------------- #
# DataFrame helpers
# --------------------------------------------------------------------------- #
def validate_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Check columns and values; return a cleaned copy or raise DataError."""
    if df is None or len(df) == 0:
        raise DataError("The file has no data rows. Please upload a CSV with at least one record.")

    df = df.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise DataError(
            "Wrong file: missing required column(s): "
            + ", ".join(missing)
            + ". Columns found: "
            + (", ".join(df.columns) or "none")
            + "."
        )
    df = df[REQUIRED_COLUMNS].copy()

    for col in TEXT_COLUMNS:
        blank = df[col].isna() | (df[col].astype(str).str.strip() == "")
        if blank.any():
            rows = _row_numbers(blank)
            raise DataError(f"Column '{col}' has blank values (CSV row {rows}).")
        df[col] = df[col].astype(str).str.strip()

    for col in NUMERIC_COLUMNS:
        numeric = pd.to_numeric(df[col], errors="coerce")
        bad = numeric.isna()
        if bad.any():
            raise DataError(f"Column '{col}' must contain numbers only (check CSV row {_row_numbers(bad)}).")
        if (numeric % 1 != 0).any():
            raise DataError(f"Column '{col}' must contain whole numbers.")
        if (numeric < 0).any():
            raise DataError(f"Column '{col}' cannot contain negative numbers (CSV row {_row_numbers(numeric < 0)}).")
        df[col] = numeric.astype(int)

    over = df["classes_attended"] > df["classes_held"]
    if over.any():
        raise DataError(f"classes_attended is greater than classes_held (CSV row {_row_numbers(over)}).")

    dup = df.duplicated(subset=["student_id", "subject"], keep=False)
    if dup.any():
        raise DataError(f"Duplicate student_id + subject combination found (CSV row {_row_numbers(dup)}).")

    return df.reset_index(drop=True)


def _row_numbers(mask: pd.Series, limit: int = 5) -> str:
    rows = [str(i + 2) for i in mask[mask].index[:limit]]  # +2: header line + 1-based
    extra = "" if mask.sum() <= limit else ", ..."
    return ", ".join(rows) + extra


def compute_attendance(df: pd.DataFrame) -> pd.DataFrame:
    """Add attendance_pct, shortfall_pct, classes_needed, max_possible_pct and status."""
    out = df.copy()
    held, att, rem = out["classes_held"], out["classes_attended"], out["remaining_classes"]
    out["attendance_pct"] = [attendance_percent(h, a) for h, a in zip(held, att)]
    out["attendance_pct"] = out["attendance_pct"].astype(float)  # None -> NaN
    out["shortfall_pct"] = (TARGET_PERCENT - out["attendance_pct"]).clip(lower=0).round(2)
    out["classes_needed"] = [classes_needed(h, a) for h, a in zip(held, att)]
    out["max_possible_pct"] = pd.Series(
        [max_possible_percent(h, a, r) for h, a, r in zip(held, att, rem)], dtype="float"
    )
    out["status"] = [classify(h, a, r) for h, a, r in zip(held, att, rem)]
    return out


def at_risk_only(scored: pd.DataFrame) -> pd.DataFrame:
    return scored[scored["status"].isin(AT_RISK_STATUSES)].copy()


# --------------------------------------------------------------------------- #
# Facts handed to the LLM (only what each prompt needs, all pre-computed)
# --------------------------------------------------------------------------- #
def row_facts(row) -> dict:
    pct = float(row["attendance_pct"])
    shown_pct = round(pct, 1)
    return {
        "student_id": str(row["student_id"]),
        "section": str(row["section"]),
        "subject": str(row["subject"]),
        "classes_held": str(int(row["classes_held"])),
        "classes_attended": str(int(row["classes_attended"])),
        "remaining_classes": str(int(row["remaining_classes"])),
        "attendance_pct": f"{shown_pct:.1f}",
        "shortfall_pct": f"{TARGET_PERCENT - shown_pct:.1f}",
        "classes_needed": str(int(row["classes_needed"])),
        "max_possible_pct": f"{float(row['max_possible_pct']):.1f}",
        "status": str(row["status"]),
        "target_pct": str(TARGET_PERCENT),
    }


def section_facts(scored: pd.DataFrame, section: str) -> dict:
    sec = scored[scored["section"] == section]
    risk = at_risk_only(sec)
    avg = sec["attendance_pct"].mean()  # NaN rows (zero classes) are skipped by pandas

    by_subject = risk.groupby("subject").size().sort_values(ascending=False)
    subject_text = ", ".join(f"{s}: {n}" for s, n in by_subject.items()) or "none"

    top = risk.sort_values(["classes_needed", "shortfall_pct"], ascending=False).head(5)
    top_lines = [
        f"- {r.student_id}, {r.subject}, {r.attendance_pct:.1f}%, needs {int(r.classes_needed)} classes, "
        f"{int(r.remaining_classes)} remaining, {r.status}"
        for r in top.itertuples()
    ]
    return {
        "section": str(section),
        "total_records": str(len(sec)),
        "students": str(sec["student_id"].nunique()),
        "students_at_risk": str(risk["student_id"].nunique()),
        "at_risk_records": str(len(risk)),
        "recoverable": str(int((risk["status"] == STATUS_RECOVERABLE).sum())),
        "not_recoverable": str(int((risk["status"] == STATUS_NOT_RECOVERABLE).sum())),
        "avg_pct": "n/a" if pd.isna(avg) else f"{avg:.1f}",
        "subject_breakdown": subject_text,
        "top_cases": "\n".join(top_lines) or "- none",
        "target_pct": str(TARGET_PERCENT),
    }
