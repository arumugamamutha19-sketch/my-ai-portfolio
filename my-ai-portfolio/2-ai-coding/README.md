# 💻 2. AI Coding — Attendance Shortfall Alert System

**Project:** `Attendance Shortfall Alert System` (`Streamlit` • `Pandas` • `Groq API`)  
**Focus:** AI-assisted code generation, multi-model extraction benchmarking, and debugging deprecated API models.

---

## **1. 📂 FOLDER STRUCTURE**

```text
2-ai-coding/
├── file_extraction.py
├── logs.md
├── README.md
└── samples/
    ├── sample_1.txt
    ├── sample_2.txt
    ├── sample_3.txt
    ├── sample_4.txt
    └── sample_5.txt
```

* **`file_extraction.py`** — Python utility that extracts `student_id`, `section`, `subject`, `dates`, and `reason` from student medical/OD excuse documents to match the Streamlit app's CSV schema.
* **`logs.md`** — Structured prompt, 5-sample dataset mapping (`S011`, `S010`, `S021`, `S027`, `S030`), and 4-model extraction comparison (**ChatGPT vs. Gemini vs. Copilot vs. Claude**).
* **`samples/`** — 5 sample student medical, On-Duty (OD), and leave excuse notes used for testing.

---

## **2. 🐛 AI CODING BUG & FIX (`llm.py` IN MINI-PROJECT)**

### **Code Written by AI**
`llm.py` in the mini-project (the module that calls the Groq API and validates the AI's response) was written with Claude.  
**Full file:** [`../4-ai-mini-project/llm.py`](../4-ai-mini-project/llm.py)

### **The Bug I Found**
* **Symptom:** After clicking **"Draft student alert + parent message"**, the Streamlit app displayed:
  `Groq API error (status 404). Please try again.`
* **Isolation:** The attendance tables and pandas shortfall calculations worked properly, confirming the issue was isolated to the Groq API call.

### **How I Found It**
1. The message came from the error handling in `llm.py` (`groq.APIStatusError`, status `404` = *"Not Found"*).
2. The API key was accepted (an invalid key returns `401`), so the request reached Groq—meaning a requested resource did not exist.
3. Checking Groq's deprecation notices confirmed that `llama-3.3-70b-versatile` (used in the AI-written code) was retired on **16 August 2026**.

### **The Fix**
I updated the model name to `openai/gpt-oss-120b` and raised `max_tokens` from `500` to `1500` because `openai/gpt-oss-120b` is a reasoning model that uses part of its token budget for thinking—500 tokens could leave too little for the parent alert message itself.

**Original line (AI-written, outdated):**
```python
MODEL = "llama-3.3-70b-versatile"
...
max_tokens=500,
```

**Updated fix:**
```python
MODEL = "openai/gpt-oss-120b"
...
max_tokens=1500,
```

* **Result After Fix:** Parent and student alert messages were drafted reliably, the **"Numbers used"** box matched the exact pandas figures, and the `v1` vs. `v2` evaluation ran **40 live model calls** without API errors.

### **What I Learned**
* **Verify AI Knowledge Cutoffs:** AI-written code can use model names or limits that were valid during training but are retired today. Always check external identifiers against the provider's live documentation.
* **Clear Error Messages Speed Up Debugging:** Surfacing the exact HTTP status (`status 404`) in the UI made locating the root cause fast and straightforward.
