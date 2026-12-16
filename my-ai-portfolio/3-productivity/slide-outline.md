# AI-made slide outline

**Task:** 5-minute demo of the Attendance Shortfall Alert System.
**Drafted with:** Claude, then checked by me against my test results.

| # | Slide | Content | Speaker note |
|---|---|---|---|
| 1 | Title | Attendance Shortfall Alert System (AI-46); Naveen A; Streamlit, Pandas, Groq | Introduce the project in one line |
| 2 | Problem | Advisors cannot quickly find students below 75%; manual messages are slow | Say who uses it and why it matters |
| 3 | Solution workflow | CSV, pandas calculation, at-risk table, AI drafts, number check, export | Stress that code calculates, AI only writes |
| 4 | Live demo | Upload sample CSV; show S003 (needs 8, Recoverable) and S011 (needs 48, Not recoverable); draft a message | Show the "Numbers used" box matching the message |
| 5 | Testing | 33 automated tests passed; 10 hand-checked and edge cases incl. exactly 75% and zero classes | Mention the 5 hand-checked formula cases |
| 6 | Improvement | One prompt change: quote the numbers exactly; v1 16/20 to v2 20/20 | Be honest: small test, one run |
| 7 | Responsible AI | Numbers from code, tone check, no contact details, synthetic data, editable messages | Mention the retired-model bug as a lesson |

## What I verified
- [ ] Slide 4 values (S003 needs 8, S011 needs 48) match the app
- [ ] Slide 5 and 6 numbers match test-log.md
- [ ] Every claim can be shown live or in the repository
