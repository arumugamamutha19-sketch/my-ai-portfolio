"""Attendance Shortfall Alert System - Streamlit UI (AI-46)."""
import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

import llm
import logic

load_dotenv()

SAMPLE_PATH = Path(__file__).parent / "data" / "attendance.csv"
MAX_BULK = 30  # cap on one "draft for all" run, to stay within API rate limits

st.set_page_config(page_title="Attendance Shortfall Alert System", page_icon="📋", layout="wide")


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def get_api_key():
    """Read GROQ_API_KEY from st.secrets first, then from the environment / .env."""
    try:
        key = st.secrets.get("GROQ_API_KEY")
    except Exception:  # no secrets file configured
        key = None
    return key or os.getenv("GROQ_API_KEY")


def load_data(source) -> pd.DataFrame:
    try:
        raw = pd.read_csv(source)
    except pd.errors.EmptyDataError:
        raise logic.DataError("The file is empty. Please upload a CSV with a header row and data.") from None
    except (pd.errors.ParserError, UnicodeDecodeError):
        raise logic.DataError("This file could not be read as a CSV. Please upload a valid .csv file.") from None
    return logic.validate_dataframe(raw)


def record_key(row) -> str:
    return f"{row['student_id']}|{row['subject']}"


def show_warnings(result: llm.Result):
    if result.source == "template":
        st.warning(
            "The AI draft did not pass the number/tone check ("
            + "; ".join(result.problems)
            + "). A safe template message with the exact numbers is shown instead."
        )


# --------------------------------------------------------------------------- #
# Sidebar: data source + settings
# --------------------------------------------------------------------------- #
st.title("📋 Attendance Shortfall Alert System")
st.caption(
    "Upload attendance, see who is below 75%, how many classes they need, and get ready-to-send messages. "
    "All numbers are calculated with pandas; the AI only writes the words."
)

api_key = get_api_key()
with st.sidebar:
    st.header("Data")
    source_choice = st.radio("CSV source", ["Upload a CSV", "Use sample CSV"])
    uploaded = None
    if source_choice == "Upload a CSV":
        uploaded = st.file_uploader("Upload attendance.csv", type=["csv"])
    st.caption("Required columns: " + ", ".join(logic.REQUIRED_COLUMNS))
    st.header("AI")
    st.caption(f"Model: `{llm.MODEL}` (Groq)  \nPrompts: `{llm.PROMPT_VERSION}`")
    if not api_key:
        st.warning("GROQ_API_KEY not found. Tables work, but message drafting is disabled.")

if source_choice == "Use sample CSV":
    source, source_id = SAMPLE_PATH, "sample"
elif uploaded is not None:
    source, source_id = uploaded, f"{uploaded.name}:{uploaded.size}"
else:
    st.info("Upload a CSV in the sidebar, or choose 'Use sample CSV'.")
    st.stop()

try:
    df = load_data(source)
except logic.DataError as err:
    st.error(str(err))
    st.stop()

# New file -> forget messages drafted for the previous one
if st.session_state.get("source_id") != source_id:
    st.session_state["source_id"] = source_id
    st.session_state["messages"] = {}
    st.session_state["summaries"] = {}
messages = st.session_state["messages"]
summaries = st.session_state["summaries"]

# --------------------------------------------------------------------------- #
# 1. Preview + metrics
# --------------------------------------------------------------------------- #
st.subheader("1. Data preview")
st.dataframe(df, height=250)

scored = logic.compute_attendance(df)
at_risk = logic.at_risk_only(scored)
n_rec = int((at_risk["status"] == logic.STATUS_RECOVERABLE).sum())
n_not = int((at_risk["status"] == logic.STATUS_NOT_RECOVERABLE).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Records", len(scored))
c2.metric("Below 75%", len(at_risk))
c3.metric("Recoverable", n_rec)
c4.metric("Not recoverable", n_not)

n_zero = int((scored["status"] == logic.STATUS_NO_CLASSES).sum())
if n_zero:
    st.info(f"{n_zero} record(s) have zero classes held, so attendance is undefined and they are not flagged.")

# --------------------------------------------------------------------------- #
# 2. At-risk table
# --------------------------------------------------------------------------- #
st.subheader("2. At-risk students")
if at_risk.empty:
    st.success("No student is below 75%. Nothing to send.")
    st.stop()

f1, f2, f3 = st.columns(3)
sec_sel = f1.multiselect("Section", sorted(at_risk["section"].unique()))
sub_sel = f2.multiselect("Subject", sorted(at_risk["subject"].unique()))
sta_sel = f3.multiselect("Status", list(logic.AT_RISK_STATUSES))

view = at_risk
if sec_sel:
    view = view[view["section"].isin(sec_sel)]
if sub_sel:
    view = view[view["subject"].isin(sub_sel)]
if sta_sel:
    view = view[view["status"].isin(sta_sel)]
view = view.sort_values(["shortfall_pct", "classes_needed"], ascending=False)

TABLE_COLS = ["student_id", "section", "subject", "classes_held", "classes_attended", "remaining_classes",
              "attendance_pct", "shortfall_pct", "classes_needed", "max_possible_pct", "status"]
if view.empty:
    st.warning("No at-risk records match these filters.")
    st.stop()
st.dataframe(view[TABLE_COLS], hide_index=True)
st.caption(
    "classes_needed = classes the student must attend in a row from now on to reach 75% "
    "(formula in code: 3 x held - 4 x attended). Recoverable = classes_needed <= remaining_classes."
)

# --------------------------------------------------------------------------- #
# 3. Draft messages
# --------------------------------------------------------------------------- #
st.subheader("3. Draft alerts")
idx_choice = st.selectbox(
    "Select a record",
    options=list(view.index),
    format_func=lambda i: (
        f"{view.loc[i, 'student_id']} | {view.loc[i, 'subject']} | {view.loc[i, 'status']} | "
        f"needs {int(view.loc[i, 'classes_needed'])} classes"
    ),
)
b1, b2 = st.columns(2)
draft_one = b1.button("Draft student alert + parent message", disabled=not api_key)
draft_all = b2.button(f"Draft for all {min(len(view), MAX_BULK)} listed record(s)", disabled=not api_key)


def draft_record(row):
    facts = logic.row_facts(row)
    student = llm.generate_message("student_alert", facts, api_key)
    parent = llm.generate_message("parent_message", facts, api_key)
    messages[record_key(row)] = {
        "student": student.text, "parent": parent.text,
        "student_result": student, "parent_result": parent,
    }


try:
    if draft_one:
        with st.spinner("Drafting..."):
            draft_record(view.loc[idx_choice])
    if draft_all:
        targets = view.head(MAX_BULK)
        bar = st.progress(0.0, text="Drafting messages...")
        for n, (_, row) in enumerate(targets.iterrows(), start=1):
            draft_record(row)
            bar.progress(n / len(targets), text=f"Drafted {n} of {len(targets)}")
        if len(view) > MAX_BULK:
            st.info(f"Drafted the first {MAX_BULK}. Filter the table to draft the rest.")
except llm.LLMError as err:
    st.error(str(err))

selected = view.loc[idx_choice]
saved = messages.get(record_key(selected))
if saved:
    st.success(
        f"Numbers used in the messages (calculated in code): attendance {selected['attendance_pct']:.1f}%, "
        f"classes needed {int(selected['classes_needed'])}, remaining {int(selected['remaining_classes'])}."
    )
    t1, t2 = st.tabs(["Student alert", "Parent message"])
    with t1:
        show_warnings(saved["student_result"])
        saved["student"] = st.text_area("Student alert", saved["student"], height=240,
                                        key=f"stu_{record_key(selected)}")
    with t2:
        show_warnings(saved["parent_result"])
        saved["parent"] = st.text_area("Parent message", saved["parent"], height=240,
                                       key=f"par_{record_key(selected)}")
else:
    st.caption("No messages drafted for this record yet.")

# --------------------------------------------------------------------------- #
# 4. Section summary for HOD
# --------------------------------------------------------------------------- #
st.subheader("4. Section summary for the HOD")
section_pick = st.selectbox("Section", sorted(scored["section"].unique()))
if st.button("Write HOD summary", disabled=not api_key):
    try:
        with st.spinner("Writing summary..."):
            summaries[section_pick] = llm.generate_message(
                "section_summary", logic.section_facts(scored, section_pick), api_key
            )
    except llm.LLMError as err:
        st.error(str(err))
if section_pick in summaries:
    res = summaries[section_pick]
    show_warnings(res)
    st.text_area("HOD summary", res.text, height=260, key=f"sum_{section_pick}")

# --------------------------------------------------------------------------- #
# 5. Export
# --------------------------------------------------------------------------- #
st.subheader("5. Export")
export = at_risk[TABLE_COLS].copy()
keys = at_risk.apply(record_key, axis=1)
export["student_alert"] = keys.map(lambda k: messages.get(k, {}).get("student", ""))
export["parent_message"] = keys.map(lambda k: messages.get(k, {}).get("parent", ""))
drafted = int((export["student_alert"] != "").sum())
st.download_button(
    f"Download at-risk CSV ({drafted} of {len(export)} with messages)",
    data=export.to_csv(index=False).encode("utf-8"),
    file_name="attendance_alerts.csv",
    mime="text/csv",
)
