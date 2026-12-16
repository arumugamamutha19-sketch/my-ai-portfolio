# ⚡ 3. AI Productivity — Attendance Shortfall Alert System

**Project:** `Attendance Shortfall Alert System` (`Streamlit` • `Pandas` • `Groq API` • `openai/gpt-oss-120b`)  
**Focus:** Automating academic email summaries, HOD reports, and presentation outlines using structured prompt constraints.

---

## **1. 📂 FOLDER STRUCTURE**

```text
3-productivity/
├── email.md
├── README.md
├── slide-outline.md
└── summary.md
```

* **[`email.md`](./email.md)** — Raw multi-faculty email thread, prompt template, and AI-generated action summary.
* **[`slide-outline.md`](./slide-outline.md)** — Presentation deck outline for the Attendance Shortfall Alert System review.
* **[`summary.md`](./summary.md)** — Executive summary of attendance shortfall metrics across Sections A, B, and C.

---

## **2. 📧 AI EMAIL SUMMARY (ATTENDANCE SHORTFALL REVIEW)**

### **Structured Prompt Used**
* **ROLE:** You are an academic coordinator assisting a college Head of Department (HOD).
* **TASK:** Summarize a multi-sender faculty email thread on semester attendance shortfalls (`<75%` threshold) into **Key Numbers**, **Decisions Made**, and **Action Items (Owner + Deadline)** under 120 words.
* **CONTEXT:** Our Streamlit app analyzed 90 student-subject records across Sections A, B, and C for Physics, Chemistry, and Mathematics using `3 * held - 4 * attended`.
* **INSTRUCTIONS / CONSTRAINTS:** Use only exact figures and student IDs (`S011`, `S010`, `S021`, `S027`, `S030`) present in the email thread with zero invented data.

### **AI-Generated Summary Output**

* **📊 Key Numbers:**
  * **Total Records Audited:** 90 across Sections A, B, and C.
  * **Below 75% Threshold:** 32 records (**23 recoverable**, **9 non-recoverable**).
  * **Key Flagged Cases:** `S011` (Section B Physics – needs 48 classes; non-recoverable), `S021` & `S027` (Section C Mathematics – non-recoverable at 63.64%), `S010` (Section A Chemistry – recoverable at 61.11%), and `S030` (Section C Physics – recoverable at 65.00%).

* **✅ Decisions Made:**
  * Medical leave for `S011` (10–12 Dec) and dental surgery follow-up for `S030` (16 Dec) were logged, though `S011` still falls short of the 75% requirement.
  * HOD approved immediate parent shortfall notifications ahead of internal assessment hall-ticket generation.

* **📌 Action Items:**
  * **All Subject Faculty:** Dispatch automated parent shortfall alerts for all **23 recoverable records** via the Streamlit app by **Thursday, 18 Dec 2026**.
  * **Class Advisors (Sections A, B & C):** Schedule mandatory parent counseling for the **9 non-recoverable cases** before **Monday, 21 Dec 2026**.
  * **Physics Faculty:** Verify and send parent warning notices for `S011` and `S030` by **Friday, 5:00 PM**.

---

## **3. 💡 KEY PRODUCTIVITY TAKEAWAYS**
* **Zero-Hallucination Grounding:** Locking the prompt to exact student IDs and pandas metrics prevents AI from inventing attendance percentages.
* **Action-First Formatting:** Forcing **Key Numbers**, **Decisions Made**, and **Owner + Deadline** bullets turns long email threads into ready-to-execute tasks in seconds.
