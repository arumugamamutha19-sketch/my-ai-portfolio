# Naveen A: Personal AI Portfolio

- **Register Number:** 44130303
- **Year / Degree / Department:** III Year, B.E. Electronics and Communication Engineering
- **Course / Batch:** T.I.M.E. Generative AI - Placement Training
- **GitHub Profile:** https://github.com
- **Main Capstone App URL (`4-ai-mini-project` — Attendance Shortfall Alert System):** https://aru-4-miniprojectattendance-alertattendance-alertapp-jejo4l.streamlit.app/
- **Document Extractor App URL (`2-ai-coding` — Attendance Document Extractor):**https://arumugamamutha19-sketch-my-my-ai-portfolio2-ai-codingapp-7efqzx.streamlit.app/

---

## 🛠️ Skills Learned
- Prompt engineering with before-and-after measurement
- AI-assisted coding and debugging (reading API errors, fixing outdated AI-written code, resolving cloud deployment path issues)
- Python and `pandas` for data handling, regex extraction, and attendance calculations
- Building and deploying interactive Streamlit web apps (including Groq API integration)
- Unit testing and edge cases (exactly 75% attendance threshold, zero classes held, missing field fallbacks)
- Responsible AI: hallucination checks, tone checks, local privacy-first processing, and secret handling
- Git, GitHub version control, and live deployment on Streamlit Community Cloud

---

## 📂 Portfolio Contents

| # | Folder / File | What is Inside | Key Deliverables & Live URLs |
| :--- | :--- | :--- | :--- |
| **1** | **[1-prompt-templates](1-prompt-templates/)** | Five structured prompts with weak version, improved version, and measured results | [README.md](1-prompt-templates/README.md) |
| **2** | **[2-ai-coding](2-ai-coding/)** | AI-assisted Attendance Document Extractor (`AI-46`): regex parser, bugs fixed, and interactive Streamlit UI (**100% accuracy — 5/5 docs, 25/25 fields**) | [README.md](2-ai-coding/README.md) · [file_extraction.py](2-ai-coding/file_extraction.py) · [app.py](2-ai-coding/app.py) · [logs.md](2-ai-coding/logs.md) · [result.md](2-ai-coding/result.md) · [samples/](2-ai-coding/samples/) <br> **Live URL:** https://streamlit.app |
| **3** | **[3-productivity](3-productivity/)** | AI-generated summary, professional email, and slide outline, each audited with human verification notes | [summary.md](3-productivity/summary.md) · [email.md](3-productivity/email.md) · [slide-outline.md](3-productivity/slide-outline.md) |
| **4** | **[4-ai-mini-project](4-ai-mini-project/)** | Individual capstone mini-project: **Attendance Shortfall Alert System (AI-46)** with problem framing, workflow, tests, failure modes, and improvements | [README.md](4-ai-mini-project/README.md) <br> **Live Main App URL:** https://streamlit.app |
| **5** | **[5-reflection.md](5-reflection.md)** | Critical reflection on what AI did well, where it failed, and key engineering takeaways | [5-reflection.md](5-reflection.md) |

---

## ✅ Final Summary & Verification Notes

| # | Evaluation Pillar | Key Outcomes & Verification Evidence |
| :--- | :--- | :--- |
| **1** | **Overall Portfolio Completeness** | All 5 core modules (`1-prompt-templates` through `5-reflection.md`) are complete, documented with structured READMEs, and verified with zero runtime errors. |
| **2** | **Verified Technical Execution (`2-ai-coding`)** | Delivered a zero-dependency regex extractor ([`file_extraction.py`](2-ai-coding/file_extraction.py)) paired with a deployed Streamlit UI ([`app.py`](2-ai-coding/app.py)) achieving **100% accuracy (5/5 documents, 25/25 fields, 0 `"Not Found"` values)** at https://streamlit.app. |
| **3** | **Real Debugging & Engineering Growth** | Documented concrete AI-assisted bug fixes in [`logs.md`](2-ai-coding/logs.md), including multi-alias regex groups (`Student ID`, `Roll No`, `Register No`, `ID`), `"Not Found"` crash fallbacks, and dynamic path resolution (`os.path.abspath(__file__)`) for Streamlit Cloud. |
| **4** | **End-to-End Domain Cohesion (`AI-46`)** | Connected the document extraction pipeline (`2-ai-coding`) directly to the **Attendance Shortfall Alert System (`4-ai-mini-project`)** deployed at https://streamlit.app, enabling faculty to verify valid Medical/OD leaves before issuing parent alerts. |
| **5** | **Responsible AI & Data Privacy** | Audited AI outputs for hallucinations and tone, kept secrets/API keys out of GitHub, and processed sensitive student medical/leave notes **100% locally** using synthetic student IDs (`S010`–`S030`). |
