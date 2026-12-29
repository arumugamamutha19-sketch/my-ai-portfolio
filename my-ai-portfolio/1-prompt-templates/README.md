# 📝 Prompt Templates — Attendance Shortfall Alert System (AI-46)

| Project | Model Evaluated | Scope | Headline Result |
| :--- | :--- | :--- | :--- |
| **Attendance Shortfall Alert System (AI-46)** | `openai/gpt-oss-120b` (Groq) | 5 Prompt Templates (Original vs. Improved) | **100% (20/20)** exact-number accuracy; **4.8 / 5** rubric avg |

---

## 1. 📊 RESULTS AT A GLANCE

| # | Prompt Template | Evaluation Method | Original | Improved | Gain |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Attendance Alert Message** | Real model, 20 messages, automated number check | 16 / 20 (80%) | **20 / 20 (100%)** | **+4 messages** |
| **2** | **Email to a Trainer** | 5-point rubric (avg of 3 runs) | 1.7 / 5 | **5.0 / 5** | **+3.3** |
| **3** | **Summary of a Document** | 5-point rubric (avg of 3 runs) | 1.7 / 5 | **4.7 / 5** | **+3.0** |
| **4** | **Debugging Help** | 5-point rubric (avg of 3 runs) | 1.3 / 5 | **5.0 / 5** | **+3.7** |
| **5** | **Slide Outline** | 5-point rubric (avg of 3 runs) | 1.3 / 5 | **4.7 / 5** | **+3.4** |
| | **Average (Prompts 2 to 5)** | **5-point rubric (12 total runs)** | **1.5 / 5** | **4.8 / 5** | **+3.3** |

### 📈 Visual Evaluation Charts
<img width="458" height="524" alt="image" src="https://github.com/user-attachments/assets/0fd1ace0-4e2a-4831-9ec7-426a1a98754b" />





<img width="433" height="572" alt="image" src="https://github.com/user-attachments/assets/b5e65d69-0043-4945-8939-34b860ccddeb" />



![Prompts 2 to 5 results](all_prompts_results.png)

<img width="2400" height="1440" alt="all_prompts_results" src="https://github.com/user-attachments/assets/ce68559b-dcc4-470f-a37c-5ea02f35dbf8" />





| Prompt Group | Test Method | Scoring Rule |
| :--- | :--- | :--- |
| **Prompt 1** | Live Groq model (`openai/gpt-oss-120b`) across 20 messages (10 students × student + parent alerts) | Automated Python script checks exact character-for-character match for all numbers |
| **Prompts 2 to 5** | 3 independent runs each for Original (weak) and Improved versions on identical inputs | 5-point checklist (1 pt per criterion met), averaged across the 3 runs |

---

## 2. 🧩 REUSABLE 6-PART PROMPT FRAMEWORK

    ROLE:    You are [who], writing for [audience].
    TASK:    [one clear job, one sentence].
    FACTS:   Use only these facts. Do not calculate or invent anything else: [facts]
    EXACT:   Copy these values character for character: [numbers / links / names]
    RULES:   [tone, things to avoid, privacy limits]
    FORMAT:  [length, number of points, structure, sign-off]

| Design Principle | How It Improved Output Quality | Measured Impact |
| :--- | :--- | :--- |
| **Fixed Format & Word Caps** | Bullet counts and strict word limits made responses verifiable | Lifted Prompts 2–5 from **1.5 / 5** to **4.8 / 5** |
| **"Use Only These Facts"** | Prevented the LLM from inventing links, policies, or contact info | Eliminated hallucinations in Prompts 2, 3, and 5 |
| **Verbatim Number Rule** | Forced exact copying of Python-calculated attendance figures | Fixed all 4 errors in Prompt 1 (**80% → 100%**) |
| **Numbered Step-by-Step Output** | Required cause, minimal fix, and verification in order | Achieved **5.0 / 5** across every run in Prompt 4 |
| **Code + LLM Separation** | `pandas` computes all math; LLM only writes empathetic text | Zero arithmetic errors in student-facing alerts |

---

## 3. 🎯 PROMPT 1: ATTENDANCE ALERT MESSAGE (PRODUCTION TEMPLATE)

### ❌ Original Prompt (v1)
    Write a short, supportive attendance alert addressed to a student.

    Facts:
    Student ID: {student_id}
    Section: {section}
    Subject: {subject}
    Classes held so far: {classes_held}
    Classes attended: {classes_attended}
    Classes remaining in the semester: {remaining_classes}
    Current attendance: {attendance_pct}%
    Required attendance: {target_pct}%
    Shortfall: {shortfall_pct} percentage points
    Classes still needed to reach {target_pct}% (attending every class from now on): {classes_needed}
    Recovery status: {status}

    State the shortfall and explain the recovery path. If the status is "Not recoverable", say honestly that attending every remaining class gives {max_possible_pct}% and suggest meeting the class advisor. Keep it under 130 words.

### ✅ Improved Prompt (v2 — Verbatim Block Added)
    Quote these numbers exactly - copy them character for character, never round, reword or recalculate them:
    - Current attendance: {attendance_pct}%
    - Shortfall: {shortfall_pct} percentage points
    - Classes needed: {classes_needed}

### 📋 Version Check Table (Automated Exact-Number Verification)

| Version | Messages Tested | Passed | Failed | Pass Rate | Failure Audit & File Links |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Original (v1)** | 20 (10 students × 2) | 16 | 4 | 80% | Omitted `classes_needed` for `S006` Math (4), `S015` Chem (30), and `S011` Physics student + parent (48) — [v1](../4-ai-mini-project/prompts/v1) |
| **Improved (v2)** | 20 (10 students × 2) | **20** | **0** | **100%** | **Zero missing or altered figures across all 20 messages** — [v2](../4-ai-mini-project/prompts/v2) · [prompt_eval.md](../4-ai-mini-project/results/prompt_eval.md) |

### 🚀 Final Production Prompt Used by the App (System Rules + Improved Prompt)
    You are a writing assistant for a college class advisor. You draft attendance messages.

    Rules:
    - Use ONLY the facts supplied. Never calculate, estimate, round or change any number.
    - Tone: warm, respectful and supportive. Never threaten, and never mention punishment, penalties, detention or disciplinary action. Do not blame anyone.
    - Do not include phone numbers, email addresses or any other contact details. Do not invent names, dates or policies.
    - Plain text only: no markdown, no bullet symbols, no [bracketed placeholders].
    - Sign off as "Class Advisor".

    Write a short, supportive attendance alert addressed to a student.

    Facts:
    Student ID: {student_id}
    Section: {section}
    Subject: {subject}
    Classes held so far: {classes_held}
    Classes attended: {classes_attended}
    Classes remaining in the semester: {remaining_classes}
    Current attendance: {attendance_pct}%
    Required attendance: {target_pct}%
    Shortfall: {shortfall_pct} percentage points
    Classes still needed to reach {target_pct}% (attending every class from now on): {classes_needed}
    Recovery status: {status}

    Quote these numbers exactly - copy them character for character, never round, reword or recalculate them:
    - Current attendance: {attendance_pct}%
    - Shortfall: {shortfall_pct} percentage points
    - Classes needed: {classes_needed}

    State the shortfall and explain the recovery path. If the status is "Not recoverable", say honestly that attending every remaining class gives {max_possible_pct}% and suggest meeting the class advisor. Keep it under 130 words.

---

## 4. 📧 PROMPT 2: EMAIL TO A TRAINER

### ❌ Original Prompt (Weak)
    Write an email to my trainer about my project.

### ✅ Improved Prompt
    You are a student writing to your trainer. Write a polite, formal email, under 120 words, to submit my GitHub portfolio.
    Include: a subject line; one sentence on what the project does; the repository link {repo_link}; the live app link {app_link}; one line asking for feedback.
    Use only these facts and do not invent anything else: {facts}

### 📋 Version Check & 5-Point Rubric Table

| # | Checklist Criterion (1 pt each) | Original | Improved |
| :--- | :--- | :--- | :--- |
| 1 | Clear subject line included | ❌ 1/3 | ✅ 3/3 |
| 2 | Contains both `{repo_link}` and `{app_link}` | ❌ 0/3 | ✅ 3/3 |
| 3 | Total length strictly under 120 words | ⚠️ 2/3 | ✅ 3/3 |
| 4 | Polite and formal student-to-trainer tone | ✅ 3/3 | ✅ 3/3 |
| 5 | Zero invented facts outside `{facts}` | ❌ 0/3 | ✅ 3/3 |
| | **Run Scores (Run 1 / Run 2 / Run 3 → Avg)** | **2, 1, 2 → 1.7 / 5** | **5, 5, 5 → 5.0 / 5** |

---

## 5. 📄 PROMPT 3: SUMMARY OF A DOCUMENT

### ❌ Original Prompt (Weak)
    Summarise this document.

### ✅ Improved Prompt
    Summarise the document below for a student in exactly 5 bullet points of at most 20 words each.
    Keep every number exactly as written. Do not add any fact that is not in the document.
    Finish with one line starting "Key requirement:".

    Document:
    {document}

### 📋 Version Check & 5-Point Rubric Table

| # | Checklist Criterion (1 pt each) | Original | Improved |
| :--- | :--- | :--- | :--- |
| 1 | Output contains exactly 5 bullet points | ❌ 0/3 | ✅ 3/3 |
| 2 | Every bullet point is 20 words or fewer | ❌ 0/3 | ⚠️ 2/3 (21 words in Run 2) |
| 3 | All numbers copied character-for-character | ⚠️ 2/3 | ✅ 3/3 |
| 4 | No outside facts added beyond `{document}` | ✅ 3/3 | ✅ 3/3 |
| 5 | Ends with a single line starting `"Key requirement:"` | ❌ 0/3 | ✅ 3/3 |
| | **Run Scores (Run 1 / Run 2 / Run 3 → Avg)** | **2, 2, 1 → 1.7 / 5** | **5, 4, 5 → 4.7 / 5** |

---

## 6. 🛠️ PROMPT 4: DEBUGGING HELP

### ❌ Original Prompt (Weak)
    Fix my code.

### ✅ Improved Prompt
    Here is my Python code and the exact error message.
    1. Explain the cause in two sentences.
    2. Show the smallest possible fix as a before/after snippet. Do not change anything unrelated.
    3. Tell me one way to confirm the fix worked.

    Code:
    {code}

    Error:
    {error}

### 📋 Version Check & 5-Point Rubric Table

| # | Checklist Criterion (1 pt each) | Original | Improved |
| :--- | :--- | :--- | :--- |
| 1 | Root cause is technically accurate | ✅ 3/3 | ✅ 3/3 |
| 2 | Cause explained in strictly two sentences | ❌ 0/3 | ✅ 3/3 |
| 3 | Minimal before/after fix snippet provided | ⚠️ 1/3 | ✅ 3/3 |
| 4 | Zero unrelated code changes introduced | ❌ 0/3 | ✅ 3/3 |
| 5 | Includes one concrete verification step | ❌ 0/3 | ✅ 3/3 |
| | **Run Scores (Run 1 / Run 2 / Run 3 → Avg)** | **1, 2, 1 → 1.3 / 5** | **5, 5, 5 → 5.0 / 5** |

---

## 7. 🖥️ PROMPT 5: SLIDE OUTLINE

### ❌ Original Prompt (Weak)
    Make slides about my project.

### ✅ Improved Prompt
    Create a 7-slide outline for a 5-minute demo of my project: {project_description}.
    Slide order: title, problem, solution workflow, live demo, testing results, improvement, responsible AI.
    For each slide give a title, exactly 3 bullets of at most 12 words, and one line of speaker notes.



	---

## 8. ✅ FINAL SUMMARY & VERIFICATION NOTES

| Category | Key Findings & Audit Details |
| :--- | :--- |
| **Overall Result** | Every improved prompt beat its weak baseline. Prompt 1 jumped from **16/20 (80%) to 20/20 (100%)** on the real model, while Prompts 2–5 rose from an average of **1.5/5 to 4.8/5 (+3.3 points)**. |
| **Best Version** | **Improved Prompt 1 (v2)** is the strongest template because it was validated programmatically via an automated exact-number check and enforces zero hallucination on student-facing numbers. |
| **Key Drivers of Gain** | Explicit formatting and word limits, `"Use only these facts"` grounding rules, verbatim number copying, numbered step-by-step outputs, and keeping all arithmetic inside Python (`pandas`) rather than the LLM. |
| **Imperfect Runs** | Two improved runs scored **4/5** (Prompt 3 Run 2 slightly exceeded the 20-word bullet cap, and Prompt 5 Run 3 missed one 12-word bullet constraint), while Prompt 1 v1 omitted `classes_needed` on 4 messages prior to v2. |
| **Honest Limitations** | Sample sizes are modest (20 messages for Prompt 1; 3 runs each for Prompts 2–5). Prompts 2–5 were scored manually against a checklist, and LLM non-determinism means scores can vary slightly across repeated trials. |
| **Responsible AI Safeguards** | All prompts prohibit inventing facts, policies, or contact details, and the application validates every figure against Python-computed ground truth before displaying any alert. |

