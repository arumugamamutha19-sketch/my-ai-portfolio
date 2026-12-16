# AI Coding Logs — Attendance Document Extraction (`file_extraction.py`)

## 1. Objective
Build an AI-generated Python extractor (`file_extraction.py`) for the **Attendance Shortfall Alert System** (`student_id, section, subject, classes_held, classes_attended, remaining_classes`) to extract structured fields (`student_id`, `section`, `subject`, `dates`, `reason`) from **5 sample student medical/OD excuse documents**, and compare extraction consistency across **ChatGPT, Gemini, Copilot, and Claude**.

---

## 2. Prompt Used to Generate `file_extraction.py`
> **ROLE:** You are a Python developer building data-extraction utilities for a college Attendance Shortfall Alert System.  
> **TASK:** Write a Python script named `file_extraction.py` that reads 5 student medical/OD/leave notes from a `samples/` folder and extracts `student_id` (format `S001`–`S030`), `section` (`A`, `B`, `C`), `subject` (`Physics`, `Chemistry`, `Mathematics`), `dates`, and `reason`.  
> **CONTEXT:** In our Streamlit app, pandas flags 32 records below 75% (23 recoverable, 9 not recoverable using `3 * held - 4 * attended`) and `openai/gpt-oss-120b` drafts parent alert messages. Extracting `student_id`, `section`, and `subject` from student excuse documents lets faculty verify excused absences before sending parent alerts.  
> **INSTRUCTIONS / CONSTRAINTS:** Use standard Python libraries (`glob`, `json`, `os`, `re`) with no external paid API dependencies so it runs locally offline.  
> **FORMAT:** Output clean JSON tagged with `"Attendance Shortfall Alert System"`.

---

## 3. Sample Attendance Documents (5 Records from App Dataset)

| Sample | File | Student ID | Section | Subject | App Status (From Dataset) | Dates | Reason |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Sample 1 | `samples/sample_1.txt` | `S011` | B | Physics | Not recoverable (needs 48 classes) | 10-12-2026 to 12-12-2026 | Viral fever and acute throat infection |
| Sample 2 | `samples/sample_2.txt` | `S010` | A | Chemistry | Recoverable (61.11% -> 75%) | 14 Dec 2026 | Inter-College AI Hackathon |
| Sample 3 | `samples/sample_3.txt` | `S021` | C | Mathematics | Not recoverable (63.64% -> 73.33%) | 2026-12-15 | University Zone Basketball Tournament |
| Sample 4 | `samples/sample_4.txt` | `S027` | C | Mathematics | Not recoverable (63.64% -> 73.33%) | 01/12/2026 to 03/12/2026 | Family medical emergency |
| Sample 5 | `samples/sample_5.txt` | `S030` | C | Physics | Recoverable (65.00% -> 76.67%) | 16.12.2026 | Outpatient dental surgery follow-up |

---

## 4. 4-Model Extraction Comparison: ChatGPT vs. Gemini vs. Copilot vs. Claude

| Model | Extraction Accuracy (5/5) | Date Formatting Behavior | JSON & Schema Adherence | Key Observation |
| :--- | :--- | :--- | :--- | :--- |
| **ChatGPT** | 5 / 5 | Automatically converted single dates to `YYYY-MM-DD` (e.g., `14 Dec 2026` -> `2026-12-14`) | Clean JSON object; added an extra summary sentence outside the code block | Best at normalizing inconsistent date formats without being asked |
| **Gemini** | 5 / 5 | Preserved exact raw date strings from each document (`10-12-2026 to 12-12-2026`, `16.12.2026`) | Returned a single valid JSON array matching all requested keys | Most faithful to exact source text and parenthetical notes |
| **Copilot** | 5 / 5 | Preserved raw dates, but shortened Sample 1's reason by dropping `(advised 3 days rest)` | Valid JSON, though it renamed `student_id` to `id` in Sample 2 until corrected | Fast inline extraction, but slightly less strict on exact JSON key names |
| **Claude** | 5 / 5 | Kept exact date strings and structured date ranges cleanly | Strictly output pure JSON only with zero extra conversational text | Strictest adherence to schema constraints and clean parser-ready output |

---

## 5. Bug Found & Fixed in `file_extraction.py`
* **Bug:** The initial AI-generated regex only checked for `Student ID:` and `Section:`, causing Sample 2 (`ID:`, `Sec:`, `Course:`), Sample 3 (`Roll No:`, `Period:`), and Sample 4 (`Register No:`, `Purpose:`) to return `"Not Found"`.
* **Fix:** Updated the regex patterns to cover all label variations (`Student ID|ID|Roll No|Register No`, `Section|Sec`, and `Subject|Course`) so all 5 student records map cleanly to our Streamlit CSV schema (`student_id, section, subject`).

---

## 6. Key Takeaways
* Testing across **ChatGPT, Gemini, Copilot, and Claude** on the same 5 attendance documents shows that every model makes subtle assumptions (date normalization, key naming, or trimming parenthetical notes) unless strict JSON schema rules are enforced in the prompt.
* Combining regex-based local parsing (`file_extraction.py`) with LLM message drafting (`openai/gpt-oss-120b` in the Streamlit app) keeps student data extraction fast, deterministic, and offline-capable.
