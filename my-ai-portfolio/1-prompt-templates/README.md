📝 Prompt Templates — Attendance Shortfall Alert System (AI-46)

Project: Attendance Shortfall Alert System (AI-46)
Model Evaluated: openai/gpt-oss-120b (via Groq)
Evaluation Scope: 5 Prompt Templates (Original Weak vs. Improved Structured)
Key Result: 100% (20/20) exact-number accuracy on production alerts; 4.8 / 5 average across general tasks

1. 📊 RESULTS AT A GLANCE


#	Prompt Template	Evaluation Method	Original	Improved	Gain
1
	Attendance Alert Message	Real model, 20 messages, automated number check	16 / 20 (80%)	20 / 20 (100%)	+4 messages
2
	Email to a Trainer	5-point rubric (avg of 3 runs)	1.7 / 5	5.0 / 5	+3.3
3
	Summary of a Document	5-point rubric (avg of 3 runs)	1.7 / 5	4.7 / 5	+3.0
4
	Debugging Help	5-point rubric (avg of 3 runs)	1.3 / 5	5.0 / 5	+3.7
5
	Slide Outline	5-point rubric (avg of 3 runs)	1.3 / 5	4.7 / 5	+3.4
	Average (Prompts 2 to 5)	5-point rubric (12 total runs)	1.5 / 5	4.8 / 5	+3.3


📈 Visual Evaluation Charts


🔍 How Results Are Measured

text
- Prompt 1 (Automated Check): Tested on the live Groq model (openai/gpt-oss-120b) across 20 messages (10 students x student + parent alerts). A Python verification script checked that every calculated figure appeared character-for-character in the output.
- Prompts 2 to 5 (Rubric Check): Evaluated against a strict 5-point checklist (1 point per criterion met). Both the weak and improved prompts were run 3 times on identical inputs and averaged.
Use code with caution.

2. 🧩 REUSABLE 6-PART PROMPT FRAMEWORK

text
ROLE:    You are [who], writing for [audience].
TASK:    [one clear job, one sentence].
FACTS:   Use only these facts. Do not calculate or invent anything else: [facts]
EXACT:   Copy these values character for character: [numbers / links / names]
RULES:   [tone, things to avoid, privacy limits]
FORMAT:  [length, number of points, structure, sign-off]
Use code with caution.

💡 Why This Framework Works

1. Fixed Format & Word Limits: Bullet counts and word caps make outputs checkable, lifting Prompts 2–5 from 1.5/5 to 4.8/5.
2. "Use Only These Facts": Eliminates hallucinated links, policies, or contact details.
3. Verbatim Number Rule: Fixed the production bug in Prompt 1, raising pass rate from 80% (16/20) to 100% (20/20).
4. Numbered Step-by-Step Output: Ensured complete debugging responses on every run (5.0/5).
5. Code + LLM Separation: Python (pandas) computes all attendance math; the LLM only drafts empathetic phrasing.

3. 🎯 PROMPT 1: ATTENDANCE ALERT MESSAGE (PRODUCTION TEMPLATE)

Task: Write a supportive alert to a student with exact attendance figures.

❌ Original Prompt (v1)

text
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
Use code with caution.

✅ Improved Prompt (v2 — Verbatim Block Added)

text
Quote these numbers exactly - copy them character for character, never round, reword or recalculate them:
- Current attendance: {attendance_pct}%
- Shortfall: {shortfall_pct} percentage points
- Classes needed: {classes_needed}
Use code with caution.

📋 Version Check & Automated Verification Log

text
- Test Scope: 10 students x 2 message types (Student Alert + Parent Message) = 20 total messages
- Verification Rule: Automated Python script checks exact string match for attendance_pct, shortfall_pct, and classes_needed
- v1 Result: 16 / 20 Passed (80%) | 4 Failed -> Omitted classes_needed for S006 Mathematics (4), S015 Chemistry (30), and S011 Physics student + parent (48)
- v2 Result: 20 / 20 Passed (100%) | 0 Failed -> 100% exact number preservation
- Full Prompt Files: ../4-ai-mini-project/prompts/v1 | ../4-ai-mini-project/prompts/v2
- Evidence Log: ../4-ai-mini-project/results/prompt_eval.md
Use code with caution.

Version	Passed	Failed	Accuracy
Original (v1)
	16 / 20	4	80%
Improved (v2)
	20 / 20	0	100%


🚀 Final Production Prompt Used by the App (System Rules + Improved Prompt)

text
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
Use code with caution.

4. 📧 PROMPT 2: EMAIL TO A TRAINER


❌ Original Prompt (Weak)

text
Write an email to my trainer about my project.
Use code with caution.

✅ Improved Prompt

text
You are a student writing to your trainer. Write a polite, formal email, under 120 words, to submit my GitHub portfolio.
Include: a subject line; one sentence on what the project does; the repository link {repo_link}; the live app link {app_link}; one line asking for feedback.
Use only these facts and do not invent anything else: {facts}
Use code with caution.

📋 Version Check & 5-Point Rubric

text
[1 pt] Has a clear subject line
[1 pt] Contains both {repo_link} and {app_link}
[1 pt] Total length strictly under 120 words
[1 pt] Polite and formal student-to-trainer tone
[1 pt] Zero invented facts outside {facts}
Use code with caution.

Version	Run 1	Run 2	Run 3	Average / 5
Original
	2	1	2	1.7
Improved
	5	5	5	5.0


5. 📄 PROMPT 3: SUMMARY OF A DOCUMENT


❌ Original Prompt (Weak)

text
Summarise this document.
Use code with caution.

✅ Improved Prompt

text
Summarise the document below for a student in exactly 5 bullet points of at most 20 words each.
Keep every number exactly as written. Do not add any fact that is not in the document.
Finish with one line starting "Key requirement:".

Document:
{document}
Use code with caution.

📋 Version Check & 5-Point Rubric

text
[1 pt] Output contains exactly 5 bullet points
[1 pt] Every bullet point is 20 words or fewer
[1 pt] All numbers copied character-for-character
[1 pt] No outside facts added beyond {document}
[1 pt] Ends with a single line starting "Key requirement:"
Use code with caution.

Version	Run 1	Run 2	Run 3	Average / 5
Original
	2	2	1	1.7
Improved
	5	4	5	4.7


6. 🛠️ PROMPT 4: DEBUGGING HELP


❌ Original Prompt (Weak)

text
Fix my code.
Use code with caution.

✅ Improved Prompt

text
Here is my Python code and the exact error message.
1. Explain the cause in two sentences.
2. Show the smallest possible fix as a before/after snippet. Do not change anything unrelated.
3. Tell me one way to confirm the fix worked.

Code:
{code}

Error:
{error}
Use code with caution.

📋 Version Check & 5-Point Rubric

text
[1 pt] Root cause is technically accurate
[1 pt] Cause explained in strictly two sentences
[1 pt] Minimal before/after fix snippet provided
[1 pt] Zero unrelated code changes introduced
[1 pt] Includes one concrete verification step
Use code with caution.

Version	Run 1	Run 2	Run 3	Average / 5
Original
	1	2	1	1.3
Improved
	5	5	5	5.0


7. 🖥️ PROMPT 5: SLIDE OUTLINE


❌ Original Prompt (Weak)

text
Make slides about my project.
Use code with caution.

✅ Improved Prompt

text
Create a 7-slide outline for a 5-minute demo of my project: {project_description}.
Slide order: title, problem, solution workflow, live demo, testing results, improvement, responsible AI.
For each slide give a title, exactly 3 bullets of at most 12 words, and one line of speaker notes.
Use only these facts: {facts}
Use code with caution.

📋 Version Check & 5-Point Rubric

text
[1 pt] Exactly 7 slides in the specified order
[1 pt] Exactly 3 bullet points per slide
[1 pt] Every bullet point is 12 words or fewer
[1 pt] One line of speaker notes on every slide
[1 pt] Zero invented facts outside {facts}
Use code with caution.

Version	Run 1	Run 2	Run 3	Average / 5
