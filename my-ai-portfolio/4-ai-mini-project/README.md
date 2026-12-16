# Individual AI Mini-Project: Attendance Shortfall Alert System (AI-46)

Student: Naveen A  |  Course / Batch: Generative AI - Placement Training  |  GitHub: arumugamamutha19-sketch
Live app: https://aru-4-miniprojectattendance-alertattendance-alertapp-jejo4l.streamlit.app/  |  Standalone repository: https://github.com/arumugamamutha19-sketch/attendance-shortfall-alert

## 1. Problem (one line)
Class advisors cannot quickly see which students are below 75% attendance, how many classes each one must attend to recover, and who can no longer recover, and writing a separate message for every student, parent and HOD by hand is slow.

## 2. Solution: what the AI does, step by step
1. The advisor uploads `attendance.csv` (student_id, section, subject, classes_held, classes_attended, remaining_classes).
2. **Code (pandas, not AI)** validates the file and calculates attendance %, shortfall, **classes needed** and the status (Recoverable / Not recoverable).
3. The at-risk table is shown, with filters.
4. For one record the app sends **only that record's facts** to the Groq model (`openai/gpt-oss-120b`).
5. The AI writes a supportive **student alert**, a formal **parent message**, and (per section) an **HOD summary**.
6. **Code checks the AI's draft**: are the exact numbers there? Is the tone supportive? No placeholders or contact details? If not, it retries once, then uses a safe template.
7. The advisor can edit the messages and download everything as CSV.

Key formula (in code, `logic.py`): `classes_needed = max(0, 3*held - 4*attended)`, the smallest number of consecutive classes that reaches 75%. A record is *Recoverable* if `classes_needed <= remaining_classes`.

**Prompts used:** [prompts/system.txt](prompts/system.txt), [v1](prompts/v1) (first version) and [v2](prompts/v2) (final version used by the app).

## 3. Working demo: real input, useful output
Input rows from `data/attendance.csv` and what the code calculated:

| student_id | subject | held | attended | remaining | attendance % | shortfall | classes needed | status |
|---|---|---|---|---|---|---|---|---|
| S003 | Mathematics | 40 | 28 | 24 | 70.0 | 5.0 | **8** | Recoverable |
| S011 | Physics | 40 | 18 | 10 | 45.0 | 30.0 | **48** | Not recoverable |
| S001 | Mathematics | 40 | 30 | 24 | 75.0 | 0.0 | 0 | OK (exactly 75%, not flagged) |
| S030 | Chemistry | 0 | 0 | 24 | undefined | - | 0 | No classes held (not flagged) |

Hand check for S003: (28 + 8) / (40 + 8) = 36 / 48 = 0.75.
For S011: attending all 10 remaining classes gives 28 / 50 = 56.0%, still below 75%, so Not recoverable.

Section A (computed by pandas): 30 records, 10 students, 13 records below 75% (12 recoverable, 1 not recoverable), average attendance 78.7%.

### Sample AI-written messages
> **TODO (student): paste the real messages from your running app here.** Run the app, open section 3, click "Draft student alert + parent message" for S003 Mathematics, and copy the two messages. Then delete this note.

Student alert for S003 Mathematics:
```
Dear Student,

Your attendance record for Mathematics (Section A, ID S003) shows Current attendance: 70.0%. This is a Shortfall: 5.0 percentage points from the required 75%. To meet the requirement you need to attend the next 8 classes in a row (Classes needed: 8). Since the recovery status is Recoverable, attending every remaining class will bring you to the required level. Please keep up the effort, and let us know if you need any support.

Class Advisor
```
Parent message for S003 Mathematics:
```
Dear Parent/Guardian,

I am writing regarding your child’s attendance in Mathematics (Section A), Student ID S003. To date, 40 classes have been held and 28 attended, giving a Current attendance: 70.0%. The required attendance is 75%, resulting in a Shortfall: 5.0 percentage points. With 24 classes remaining, attending every remaining session would bring the attendance to the required level; the student would need to attend Classes needed: 8 more classes to reach 75%. This situation is Recoverable, and consistent attendance will allow the student to meet the requirement.

We appreciate your support in encouraging regular attendance. Please feel free to discuss any concerns with me.

Class Advisor
```

For reference, this is the safe **backup template** the app shows if an AI draft fails the number check (it contains the same exact numbers):
```
Dear Student (S003),

Your attendance in Mathematics is 70.0%, which is 5.0 percentage points below the required 75%. If attendance is regular from now on, attending the next 8 classes in a row will bring it back to 75%. There are 24 classes left this semester, so there is time to recover.

We are here to help, so please reach out if anything is making it hard to attend.

Class Advisor
```

## 4. Testing (successful and failed cases)
| Test set | Cases | Passed | Failed |
|---|---|---|---|
| Automated tests (`python -m pytest -v`): formula, validation, output checks, prompt rendering | 33 | **33** | **0** |
| of which: 5 hand-checked formula cases + 5 edge cases (exactly 75%, zero classes held, 100%, 0 attended, just below 75%) | 10 | 10 | 0 |
| Real model, prompt v1 (10 students x 2 message types, one attempt each) | 20 | **16** | **4** |
| Real model, prompt v2 (same 20 inputs) | 20 | **20** | **0** |

Full tables: [test-log.md](test-log.md) and [results/prompt_eval.md](results/prompt_eval.md).

## 5. Failure observations
| Failure | What happened | Explanation |
|---|---|---|
| v1 message missing the exact number (4 of 20) | S006 Mathematics student alert (needs 4), S015 Chemistry student alert (needs 30), S011 Physics student alert and parent message (needs 48): the check reported "missing the exact value ... (classes_needed)". | Prompt v1 asked for the "recovery path" but never told the model to copy the number exactly, so the model sometimes described the path without stating it. This is a likely cause; I did not read each failed message. |
| Groq API error 404 | The first run showed "Groq API error (status 404)". | The model chosen in the first AI-written code (`llama-3.3-70b-versatile`) had been retired by Groq on 16 August 2026. Fixed by switching to `openai/gpt-oss-120b` (see `2-ai-coding`). |
| Known limitation | `classes_needed` assumes the student attends every upcoming class in a row. | It does not model holidays, condonation rules or subject weighting. The advisor should treat it as guidance. |

## 6. Improvement: one change, re-test, result
- **Change (only one):** added this block after the facts in each prompt: *"Quote these numbers exactly - copy them character for character, never round, reword or recalculate them"* (attendance %, shortfall, classes needed).
- **Re-test:** same 10 students, same 2 message types, one attempt each, no retry.
- **Result:** v1 16/20 to v2 20/20. **The change helped in this run.**
- **Honest caveat:** only 20 messages per version and one run; the model's output varies, so the real improvement could be smaller or larger if repeated.

## 7. Responsible AI: risks and the checks applied
| Risk | Check applied |
|---|---|
| Hallucination: the AI changes or invents a number | All numbers come from pandas; each draft must contain the exact values or it is rejected and replaced by a template with the right numbers |
| Unsupportive or threatening tone toward students | System prompt forbids threats; drafts containing words such as "detain", "penalty", "disciplinary" are rejected |
| Privacy: parent contact details, real student data | Contact details are not in the CSV or prompts; messages say "Dear Parent/Guardian" and use the student ID only; only synthetic sample data is used; drafts with emails or phone numbers are rejected |
| Whole dataset leaked into a prompt | Each prompt gets one record (or aggregated section counts), never the CSV |
| Secret key exposure | The key is read from `st.secrets` or `.env`; no key is stored in the code or in this repository |
| Over-trusting the AI | The advisor can edit every message before using it; drafts are suggestions |

## 8. Implementation and individual contribution
- `app.py`: Streamlit page (upload, preview, at-risk table, drafts, HOD summary, CSV export)
- `logic.py`: validation and all calculations
- `llm.py`: Groq call, prompt loading, output checks, API-error handling, fallback template
- `tests/`: 33 unit tests; `scripts/eval_prompts.py`: v1 vs v2 comparison with the real model

This project was built with AI assistance (the first version of the code was generated with Claude). My own work: setting up the environment and the Groq key, running the app and the tests, finding and fixing the retired-model error, running the v1 vs v2 evaluation with the real model, recording the results honestly, and publishing the work on GitHub.
