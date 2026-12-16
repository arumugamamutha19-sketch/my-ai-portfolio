# AI-made summary

**Task:** summarise the AI-46 assignment brief (the "Attendance Shortfall Alert System" PDF).
**Drafted with:** Claude, then checked by me against the PDF.

## Summary
- **Goal:** build a Streamlit app that finds students below 75% attendance and drafts alerts for students, parents and the HOD.
- **Data:** a CSV of at least 80 rows with student_id, section, subject, classes_held, classes_attended, remaining_classes.
- **Critical rule:** the number of classes needed is calculated by a formula in code, and every message must quote that exact number; it is unit-tested with 5 hand-checked cases.
- **Constraints:** Groq API only, API key from secrets or .env (never committed), counts and filters done by pandas, never the LLM.
- **Deliverables:** GitHub repo, live Streamlit link, README, test-log with at least 10 tests, one prompt change re-tested honestly.

## What I verified
- [ ] Each bullet matches the PDF (minimum 80 rows, 75% target, Groq-only, key rules, 10 tests, one prompt change)
- [ ] No fact was added that is not in the PDF
- [ ] The numbers (80 rows, 75%, 5 hand-checked cases, 10 tests) are exactly as in the PDF
