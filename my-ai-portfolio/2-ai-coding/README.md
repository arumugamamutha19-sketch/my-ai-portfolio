# 💻 AI-Assisted Coding — Attendance Document Extractor (AI-46)

> 🌐 **Live Interactive Streamlit App URL:** https://arumugamamutha19-sketch-my-my-ai-portfolio2-ai-codingapp-7efqzx.streamlit.app/

| # | Module | Core Script, UI & Logs | Input Dataset | Headline Result |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Document Extraction Pipeline** | [`file_extraction.py`](./file_extraction.py) · [`app.py`](./app.py) · [`logs.md`](./logs.md) · [`result.md`](./result.md) | 5 Synthetic Student Documents ([`samples/`](./samples)) | **100% (5 / 5)** records & **25 / 25** fields extracted with **0** errors |

> A zero-dependency Python extraction module and interactive Streamlit web app built with AI assistance for the **Attendance Shortfall Alert System (AI-46)**. Parses unstructured student medical certificates, On-Duty (OD) slips, sports letters, and parent leave notes into verified JSON and CSV matching the Streamlit app's schema (`student_id`, `section`, `subject`, `dates`, `reason`).

---

## 1. 🚀 HOW TO RUN & TEST (CLOUD & LOCALLY)

### Option A: Live Web App (No Setup Required)
* **Open the deployed dashboard directly:**https://arumugamamutha19-sketch-my-my-ai-portfolio2-ai-codingapp-7efqzx.streamlit.app/

### Option B: Run CLI Extractor Locally (Zero Dependencies)
```bash
cd 2-ai-coding
python file_extraction.py
```

### Option C: Run Streamlit UI Locally
```bash
cd 2-ai-coding
pip install -r requirements.txt
streamlit run app.py
```

| # | Pipeline Stage | Technical Details |
| :--- | :--- | :--- |
| **1** | **Input Discovery** | Automatically scans `samples/sample_*.txt` in sorted order using `glob` with UTF-8 encoding |
| **2** | **Field Extraction** | Applies case-insensitive multi-alias regex patterns (`re.IGNORECASE`) with `"Not Found"` safe defaults |
| **3** | **JSON & CSV Output** | Outputs indented UTF-8 JSON (`json.dumps(..., indent=2)`) verified against [`result.md`](./result.md) and downloadable CSV |
| **4** | **Zero-Dependency Core** | `file_extraction.py` runs out-of-the-box on **Python 3.8+** using only built-in modules (`re`, `json`, `glob`, `os`) |

---

## 2. 🏗️ CODE ARCHITECTURE & SYSTEM WORKFLOW (`file_extraction.py` & `app.py`)

```text
[Unstructured Student Notes: samples/sample_1.txt .. sample_5.txt]
                               │
                               ▼
┌────────────────────────────────────────────────────────┐
│ 1. extract_attendance_document(text, filename)         │
│    • Extracts document_type from first non-empty line  │
│    • Matches ID, Section, Subject, Dates, and Reason   │
│    • Returns safe "Not Found" fallback if missing      │
└────────────────────────────────────────────────────────┘
                               │
                               ▼
┌────────────────────────────────────────────────────────┐
│ 2. main() & Streamlit UI (app.py)                      │
│    • Batch-processes all 5 student slips deterministically │
│    • Supports file upload, raw text paste & CSV export │
└────────────────────────────────────────────────────────┘
                               │
                               ▼
┌────────────────────────────────────────────────────────┐
│ 3. Attendance Shortfall Alert System (AI-46)           │
│    • Enables faculty to verify valid Medical/OD leave  │
│      before sending parent attendance shortfall alerts │
└────────────────────────────────────────────────────────┘
```

### 🔧 Function & Engineering Breakdown

| # | Component | Responsibility | Why This Design Wins |
| :--- | :--- | :--- | :--- |
| **1** | **`extract_attendance_document()`** | Parses one raw document string into a structured 8-key dictionary | Non-capturing regex alias groups (`Student ID\|Roll No\|Register No\|ID`) prevent missed fields across varied college templates |
| **2** | **`main()`** | Batch-processes all 5 documents in [`samples/`](./samples) and prints JSON | Deterministic execution in **<5 ms** with **zero API cost**, **zero network latency**, and **zero hallucination risk** |
| **3** | **[`app.py`](./app.py)** | Interactive Streamlit web interface for class advisors | Lets faculty test built-in samples, upload `.txt` notes, or paste text and download schema-ready JSON/CSV |
| **4** | **Schema-First Keys** | Outputs `student_id`, `section`, `subject`, `dates`, `reason` | Plug-and-play alignment with the main Streamlit attendance CSV (`data/attendance.csv`) |

---

## 3. 🛠️ AI-ASSISTED DEVELOPMENT ITERATIONS (`logs.md`)

| # | Iteration | Bug / Limitation Discovered | AI-Assisted Fix Applied | Verification Result |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **v1 — Initial Draft** | Basic regex only matched `Student ID:` and `Dates:` | Generated initial Python regex parser for single-format medical certificates | Failed on OD slips using `Roll No:` or `Period:` |
| **2** | **v2 — Label Aliases** | College forms use `Roll No`, `Register No`, `Sec`, `Course`, `Remarks` | Expanded non-capturing regex groups `(?:Student ID\|ID\|Roll No\|Register No)` | **100% match** across all 5 document formats |
| **3** | **v3 — Safe Fallbacks** | Missing fields could trigger `AttributeError` on `.group(1)` | Added ternary `"Not Found"` defaults and `.strip()` whitespace cleanup | **25 / 25 fields** extracted cleanly in [`result.md`](./result.md) |
| **4** | **v4 — Streamlit Path Fix** | Relative `samples/` path failed when deployed from repository root | Resolved path dynamically via `os.path.dirname(os.path.abspath(__file__))` in [`app.py`](./app.py) | **5 / 5 samples** loaded cleanly on Streamlit Cloud |

> Full prompt history, AI code generation steps, and debugging evidence are documented in [`logs.md`](./logs.md).

---

## 4. 📂 REPOSITORY FILES IN THIS FOLDER

| # | File / Folder | Role | Description |
| :--- | :--- | :--- | :--- |
| **1** | **[`file_extraction.py`](./file_extraction.py)** | Core Python Script | Standalone regex extractor converting unstructured attendance slips into JSON |
| **2** | **[`app.py`](./app.py)** | Streamlit Web App | Interactive UI for batch testing, file upload, and JSON/CSV download <br> **Live URL:** https://arumugamamutha19-sketch-my-my-ai-portfolio2-ai-codingapp-7efqzx.streamlit.app/ |
| **3** | **[`requirements.txt`](./requirements.txt)** | UI Dependencies | Python package manifest (`streamlit`, `pandas`) for Streamlit Cloud deployment |
| **4** | **[`result.md`](./result.md)** | Verified Output | Summary table of all 5 extracted records, full JSON output, and schema notes |
| **5** | **[`logs.md`](./logs.md)** | AI Coding Log | Step-by-step record of AI prompts, iterations, bug fixes, and verification runs |
| **6** | **[`samples/`](./samples)** | Input Dataset | 5 synthetic student attendance & OD documents (`sample_1.txt` – `sample_5.txt`) with documentation |

---

## 5. ✅ FINAL SUMMARY & VERIFICATION NOTES

| # | Category | Key Findings & Audit Details |
| :--- | :--- | :--- |
| **1** | **Overall Result** | [`file_extraction.py`](./file_extraction.py) and [`app.py`](./app.py) achieved **100% extraction accuracy (5 / 5 documents, 25 / 25 fields, 0 `"Not Found"` values)** across medical certificates, hackathon OD letters, sports slips, parent leave notes, and hospital discharge summaries. |
| **2** | **Best Engineering Decision** | Using deterministic multi-alias regex (`re`) with `"Not Found"` fallbacks instead of calling a cloud LLM eliminated hallucinated student IDs, API latency, and token costs for structured form parsing. |
| **3** | **Real-World Project Impact** | Directly complements the **Attendance Shortfall Alert System (AI-46)** by allowing class advisors to cross-check valid Medical and On-Duty (OD) absences before sending shortfall alerts to parents. |
| **4** | **Honest Limitations** | Evaluated on 5 clean UTF-8 text documents; real-world deployment on scanned image PDFs or handwritten doctor notes would require an OCR pre-processing step (such as Tesseract) prior to regex extraction. |
| **5** | **Responsible AI & Privacy** | Processes student medical and leave reasons **100% locally** using Python's built-in standard library without sending sensitive health notes to external APIs, using synthetic student IDs (`S010`–`S030`). |
