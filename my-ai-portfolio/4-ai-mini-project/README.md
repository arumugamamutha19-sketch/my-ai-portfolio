# 🎓 Attendance Alert System (AI-46)

> **Student:** Naveen A | **Register No:** `44130303`  
> **Year & Branch:** III Year — B.E. Electronics and Communication Engineering  
> **Department:** Department of Electronics and Communication Engineering  
> **Live App:** https://streamlit.app  
> **GitHub Repo:** https://github.com  
> **Main Code:** https://github.com

---

## 📋 Overview & Key Metrics

* **Tech Stack:** Python, Streamlit, pandas, and Groq (`openai/gpt-oss-120b`)
* **Automated Testing:** 33 / 33 unit tests passed (100% logic accuracy)
* **Prompt Accuracy:** 20 / 20 exact-number match rate in v2 (0% math hallucinations)
* **Data Privacy:** 100% synthetic dataset (90 records across 30 students and 3 sections)

---

## ⚙️ End-to-End Architecture

```text
[Upload CSV] ──► [pandas Validation & Integer Math] ──► [Single-Record Prompt]
                                                               │
[CSV Export] ◄── [Advisor Review & Edit] ◄── [Guardrails & Retry] ◄── [Groq LLM]
```

* **Exact Math (`logic.py`):** Calculates `classes_needed = max(0, 3*held - 4*attended)` in Python so the AI never does arithmetic.
* **Status Rules:** Flags records below 75% as **Recoverable** (if `classes_needed <= remaining_classes`) or **Not recoverable**, while ignoring subjects with 0 classes held.
* **Output Guardrails (`llm.py`):** Verifies that every generated draft keeps exact figures, uses supportive wording, and contains no personal contact info or placeholders.

---

## 📊 Sample Demo Results

* **S003 (Mathematics):** 28/40 attended (70.0%), 24 remaining → needs **8** classes (**Recoverable**).
* **S011 (Physics):** 18/40 attended (45.0%), 10 remaining → needs **48** classes (**Not recoverable**).
* **S001 (Mathematics):** 30/40 attended (75.0%), 24 remaining → **0** needed (**OK**).

```text
Sample Student Alert (S003 - Mathematics):
Your attendance is 70.0% (5.0% below 75%). Attend the next 8 classes in a row 
to recover. Reach out to your advisor if you need support.
```

---

## 🧪 Evaluation & Prompt Tuning (v1 → v2)

* **Issue Found:** In v1, 4 out of 20 generated messages left out the exact `classes_needed` number, and an outdated Groq model returned a 404 error.
* **Fix Applied:** Upgraded the model to `openai/gpt-oss-120b` and added a strict instruction to copy all numbers character-for-character without rounding.
* **Result:** Exact-number accuracy jumped from **80% (16/20)** to **100% (20/20)**.

---

## 🛡️ Responsible AI & Repository Files

* **Safety & Privacy:** Blocks punitive words, excludes parent phone numbers/emails, uses synthetic data only, and keeps API keys hidden via `.gitignore`.
* **Core Files:**
  * [`app.py`](https://github.com): Streamlit UI, filters, draft editor, and CSV download.
  * `logic.py`: Input validation and deterministic attendance formulas.
  * `llm.py`: Groq integration, guardrail checks, and safe fallback templates.
  * `tests/` & `scripts/`: 33 pytest checks and prompt evaluation scripts.

---

## ✅ Final Summary & Verification Notes

* **Deployment & Testing:** Built and hosted on Streamlit Community Cloud with 33/33 automated unit tests passing and 100% (20/20) exact-number accuracy on live Groq runs.
* **Reliability:** Separating integer math in Python from text generation in Groq prevents arithmetic errors while keeping messages clear and supportive.
* **Human Oversight:** Uses synthetic records only, enforces strict privacy filters, and lets class advisors edit every draft before exporting.
