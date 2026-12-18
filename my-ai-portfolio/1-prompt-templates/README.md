1. Prompt templates: five best prompts

Each prompt below includes the original (weak) version, the improved version, and a measured evaluation result. The first prompt is used in my mini-project (Attendance Shortfall Alert System, AI-46).

Results at a glance


#	Prompt	Original	Improved	Gain
1
	Attendance alert (real model, 20 messages, automatic number check)	16 / 20 passed (80%)	20 / 20 passed (100%)	+4 messages
2
	Email to a trainer (avg of 3 runs, /5)	1.7	5.0	+3.3
3
	Summary of a document (avg of 3 runs, /5)	1.7	4.7	+3.0
4
	Debugging help (avg of 3 runs, /5)	1.3	5.0	+3.7
5
	Slide outline (avg of 3 runs, /5)	1.3	4.7	+3.4
	Average of prompts 2 to 5	1.5 / 5	4.8 / 5	+3.3

How results are measured
• Prompt 1 was tested on the real model (openai/gpt-oss-120b on Groq) using an automated Python script to verify that every calculated number appeared verbatim in the generated message.
• Prompts 2 to 5 were evaluated using a 5-point rubric. Both the weak and improved prompts were run 3 times on the same input, scored 1 point per checklist criterion met, and averaged across the 3 runs.

Reusable 6-part prompt framework

Every improved prompt follows this structured pattern:
ROLE:    You are [who], writing for [audience].
TASK:    [one clear job, one sentence].
FACTS:   Use only these facts. Do not calculate or invent anything else: [facts]
EXACT:   Copy these values character for character: [numbers / links / names]
RULES:   [tone, things to avoid, privacy limits]
FORMAT:  [length, number of points, structure, sign-off]
Why this structure works:
1. Strict format and length constraints (bullet counts, word limits) make outputs predictable and verifiable—raising Prompts 2–5 from an average of 1.5/5 to 4.8/5.
2. "Use only these facts" eliminates hallucinated links, policies, and details.
3. Verbatim number copying rules solved the failure in Prompt 1, raising accuracy from 16/20 (80%) to 20/20 (100%).
4. Numbered step-by-step instructions (Prompt 4) ensured complete answers on every single run (5.0/5).
5. Deterministic code + LLM separation: In the mini-project, pandas computes all attendance math in Python while the LLM only handles empathetic phrasing.

Prompt 1: Attendance alert message (measured, best version for my project)

Task: Write a supportive alert to a student with exact attendance figures.
Original prompt (v1):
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
Improved prompt (v2): Added this explicit verbatim constraint block immediately after the facts:
Quote these numbers exactly - copy them character for character, never round, reword or recalculate them:
- Current attendance: {attendance_pct}%
- Shortfall: {shortfall_pct} percentage points
- Classes needed: {classes_needed}
Full files: v1 | v2
Measured result (10 students x student alert and parent message, one attempt each, check = exact numbers present):

Version	Passed	Failed
Original (v1)
	16 / 20	4
Improved (v2)
	20 / 20	0

Failures in v1: S006 Mathematics student alert (needs 4), S015 Chemistry student alert (needs 30), and S011 Physics student alert and parent message (needs 48). Each omitted the exact classes-needed figure.
Evidence: prompt_eval.md.

Final production prompt used by the app (system rules + improved prompt)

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

Prompt 2: Email to a trainer

Original (weak):
Write an email to my trainer about my project.
Improved:
You are a student writing to your trainer. Write a polite, formal email, under 120 words, to submit my GitHub portfolio.
Include: a subject line; one sentence on what the project does; the repository link {repo_link}; the live app link {app_link}; one line asking for feedback.
Use only these facts and do not invent anything else: {facts}
Checklist (1 point each): has a subject line / contains both links / under 120 words / polite and formal / no invented facts.

Version	Run 1	Run 2	Run 3	Average /5
Original
	2	1	2	1.7
Improved
	5	5	5	5.0


Prompt 3: Summary of a document

Original (weak):
Summarise this document.
Improved:
Summarise the document below for a student in exactly 5 bullet points of at most 20 words each.
Keep every number exactly as written. Do not add any fact that is not in the document.
Finish with one line starting "Key requirement:".

Document:
{document}
Checklist (1 point each): exactly 5 bullets / each 20 words or fewer / numbers exact / no added facts / ends with "Key requirement:" line.

Version	Run 1	Run 2	Run 3	Average /5
Original
	2	2	1	1.7
Improved
	5	4	5	4.7


Prompt 4: Debugging help

Original (weak):
Fix my code.
Improved:
Here is my Python code and the exact error message.
1. Explain the cause in two sentences.
2. Show the smallest possible fix as a before/after snippet. Do not change anything unrelated.
3. Tell me one way to confirm the fix worked.

Code:
{code}

Error:
{error}
Checklist (1 point each): cause is correct / explained in 2 sentences / minimal before-after fix / no unrelated changes / gives a way to confirm.

Version	Run 1	Run 2	Run 3	Average /5
Original
	1	2	1	1.3
Improved
	5	5	5	5.0


Prompt 5: Slide outline

Original (weak):
Make slides about my project.
Improved:
Create a 7-slide outline for a 5-minute demo of my project: {project_description}.
Slide order: title, problem, solution workflow, live demo, testing results, improvement, responsible AI.
For each slide give a title, exactly 3 bullets of at most 12 words, and one line of speaker notes.
Use only these facts: {facts}
Checklist (1 point each): exactly 7 slides in the given order / 3 bullets each / bullets 12 words or fewer / speaker note on each slide / no invented facts.

Version	Run 1	Run 2	Run 3	Average /5
Original
	1	1	2	1.3
Improved
	5	5	4	4.7


Final summary

• Overall Result: Every improved prompt outperformed its original baseline. Prompt 1 rose from 16/20 (80%) to 20/20 (100%) on the real model, while Prompts 2–5 rose from an average of 1.5/5 to 4.8/5 (+3.3 points).
• Best Version: Improved Prompt 1 (v2) is the strongest template because it was validated programmatically via an automated exact-number check and enforces zero hallucination on student-facing numbers.
• Key Drivers of Improvement: Defining explicit output structure and word limits, restricting generation strictly to supplied facts, enforcing character-for-character copying of calculated figures, and keeping all arithmetic in Python (pandas) rather than the LLM.
• Imperfect Runs: Two improved runs scored 4/5 (Prompt 3 Run 2 slightly exceeded the 20-word bullet limit, and Prompt 5 Run 3 missed one word-count constraint), while Prompt 1 v1 dropped classes_needed on 4 messages before the verbatim rule was added.
