# 📋 AI Coding Logs — Attendance Document Extraction

> **PROJECT:** `Attendance Shortfall Alert System` (`Streamlit` • `Pandas` • `Groq API`)  
> **MODELS TESTED:** `ChatGPT` • `Gemini` • `Copilot` • `Claude`  
> **DATASET:** `5 Student Medical, On-Duty (OD) & Leave Documents`

---

> ### **1. 🎯 OBJECTIVE**
> Evaluate and compare structured data extraction across **ChatGPT, Gemini, Copilot, and Claude** using **5 sample student medical/OD excuse documents** mapped directly to the **Attendance Shortfall Alert System** CSV schema (`student_id`, `section`, `subject`, `classes_held`, `classes_attended`, `remaining_classes`).

---

> ### **2. 💬 STRUCTURED EXTRACTION PROMPT**
> * **ROLE:** You are a data-extraction assistant for a college Attendance Shortfall Alert System.
> * **TASK:** Extract `student_id` (format `S001`–`S030`), `section` (`A`, `B`, `C`), `subject` (`Physics`, `Chemistry`, `Mathematics`), `dates`, and `reason` from 5 student medical/OD/leave notes.
> * **CONTEXT:** In our Streamlit app, pandas flags 32 records below 75% (23 recoverable, 9 not recoverable using `3 * held - 4 * attended`) and `openai/gpt-oss-120b` drafts parent alert messages. Extracting `student_id`, `section`, and `subject` from student excuse documents lets faculty verify excused absences before sending parent alerts.
> * **INSTRUCTIONS / CONSTRAINTS:** Return **only clean JSON** with the exact keys listed above and zero extra commentary.
> * **FORMAT:** JSON array tagged with `"Attendance Shortfall Alert System"`.

---

> ### **3. 📂 SAMPLE ATTENDANCE DOCUMENTS (5 RECORDS FROM APP DATASET)**

| Sample | File Path | Student ID | Section | Subject | App Shortfall Status | Absence Dates | Reason |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Sample 1** | `samples/sample_1.txt` | **`S011`** | `B` | Physics | 🔴 **Not recoverable** *(needs 48 classes)* | `10-12-2026 to 12-12-2026` | Viral fever and acute throat infection |
| **Sample 2** | `samples/sample_2.txt` | **`S010`** | `A` | Chemistry | 🟢 **Recoverable** *(61.11% → 75%)* | `14 Dec 2026` | Inter-College AI Hackathon |
| **Sample 3** | `samples/sample_3.txt` | **`S021`** | `C` | Mathematics | 🔴 **Not recoverable** *(63.64% → 73.33%)* | `2026-12-15` | University Zone Basketball Tournament |
| **Sample 4** | `samples/sample_4.txt` | **`S027`** | `C` | Mathematics | 🔴 **Not recoverable** *(63.64% → 73.33%)* | `01/12/2026 to 03/12/2026` | Family medical emergency |
| **Sample 5** | `samples/sample_5.txt` | **`S030`** | `C` | Physics | 🟢 **Recoverable** *(65.00% → 76.67%)* | `16.12.2026` | Outpatient dental surgery follow-up |

---

> ### **4. ⚖️ 4-MODEL COMPARISON: CHATGPT VS. GEMINI VS. COPILOT VS. CLAUDE**

| AI Model | Accuracy | Date Formatting | JSON & Schema Adherence | Key Observation |
| :--- | :---: | :--- | :--- | :--- |
| **ChatGPT** | **`5 / 5`** | Auto-normalized single dates to `YYYY-MM-DD` *(e.g., `14 Dec 2026` → `2026-12-14`)* | Valid JSON object; added a brief summary line outside the block | Best at standardizing mixed date formats automatically |
| **Gemini** | **`5 / 5`** | Preserved exact raw date strings *(`10-12-2026 to 12-12-2026`, `16.12.2026`)* | Single valid JSON array matching all requested keys | Most faithful to original document wording and notes |
| **Copilot** | **`5 / 5`** | Preserved raw dates; trimmed `(advised 3 days rest)` in Sample 1 | Valid JSON; initially renamed `student_id` to `id` in Sample 2 | Fast extraction, but requires strict key-name constraints |
| **Claude** | **`5 / 5`** | Kept exact date strings and structured date ranges cleanly | Pure JSON output only with zero conversational filler | Strictest adherence to schema and parser-ready formatting |

---

> ### **5. 🛠️ KEY ISSUES & FIXES LOGGED**
> * **Inconsistent Field Labels:** Student documents used `Student ID:`, `ID:`, `Roll No:`, and `Register No:`. Standardizing the extraction rules to map all four labels into `student_id` eliminated `"Not Found"` errors.
> * **Schema & Key Drift:** Without explicit JSON key enforcement, models occasionally renamed `student_id` to `id` or added conversational text outside the JSON block.

---

> ### **6. 💡 KEY TAKEAWAYS**
> * **Multi-Model Benchmarking:** Testing across **ChatGPT, Gemini, Copilot, and Claude** on the same 5 attendance documents proves that every model makes subtle formatting assumptions unless strict JSON schema rules are defined.
> * **Direct Project Integration:** Mapping student excuse notes into `student_id`, `section`, and `subject` allows faculty to verify valid medical/OD absences right alongside the Attendance Shortfall Alert System's pandas flags.
