# AI Coding Logs — Attendance Document Extraction (`file_extraction.py`)

## 1. Objective
Build an AI-generated Python extractor (`file_extraction.py`) for the **Attendance Shortfall Alert System** (`student_id, section, subject, classes_held, classes_attended, remaining_classes`) to extract structured fields (`student_id`, `section`, `subject`, `dates`, `reason`) from **5 sample student medical/OD excuse documents**, and compare extraction consistency across **Gemini** and **ChatGPT**.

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

## 4. Gemini vs. ChatGPT Extraction Comparison (5 Samples)
* **Gemini Behavior:** Extracted all 5 student records accurately into a JSON array, preserving exact date ranges (`10-12-2026 to 12-12-2026`) and full reason descriptions.
* **ChatGPT Behavior:** Extracted all 5 records accurately, but normalized single dates into `YYYY-MM-DD` format unless explicitly instructed to keep raw strings.
* **Key Fix in `file_extraction.py`:** Updated regex labels to match all document variations (`Student ID|ID|Roll No|Register No`, `Section|Sec`, and `Subject|Course`) so every extracted record maps cleanly to our Streamlit CSV schema (`student_id, section, subject`).

---

## 5. Key Takeaways
* Testing on **5 diverse student documents** instead of 1 exposes label variations across medical certificates, OD letters, and parent notes.
* Mapping extracted fields directly to our CSV schema (`student_id`, `section`, `subject`) makes `file_extraction.py` immediately usable inside the Attendance Shortfall Alert System.
