# 1. Prompt templates: five best prompts

Each prompt has the original (weak) version, the improved version and a measured result.

**How results are measured**
- Prompt 1 was measured with the real model and an automatic number check (code, not opinion).
- Prompts 2 to 5 use a 5-point checklist. Run the weak prompt and the improved prompt **3 times each** on the same input, give each output 1 point per checklist item it meets, and write the average. Fill the cells marked **TO FILL** with your own scores.

---
## Prompt 1: Attendance alert message (measured)
**Task:** write a supportive alert to a student with exact numbers.

**Original prompt (v1):**
```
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
```

**Improved prompt (v2):** same prompt, with this one block added after the facts:
```
Quote these numbers exactly - copy them character for character, never round, reword or recalculate them:
- Current attendance: {attendance_pct}%
- Shortfall: {shortfall_pct} percentage points
- Classes needed: {classes_needed}
```
Full files: [v1](../4-ai-mini-project/prompts/v1/student_alert.txt), [v2](../4-ai-mini-project/prompts/v2/student_alert.txt)

**Measured result** (10 students x student alert and parent message, one attempt each, check = exact numbers present):

| Version | Passed | Failed |
|---|---|---|
| Original (v1) | 16 / 20 | 4 |
| Improved (v2) | 20 / 20 | 0 |

Evidence: [prompt_eval.md](../4-ai-mini-project/results/prompt_eval.md). Small test, one run.

---
## Prompt 2: Email to a trainer
**Original (weak):**
```
Write an email to my trainer about my project.
```
**Improved:**
```
You are a student writing to your trainer. Write a polite, formal email, under 120 words, to submit my GitHub portfolio.
Include: a subject line; one sentence on what the project does; the repository link {repo_link}; the live app link {app_link}; one line asking for feedback.
Use only these facts and do not invent anything else: {facts}
```
**Checklist (1 point each):** has a subject line / contains both links / under 120 words / polite and formal / no invented facts.

| Version | Run 1 | Run 2 | Run 3 | Average /5 |
|---|---|---|---|---|
| Original | TO FILL | TO FILL | TO FILL | TO FILL |
| Improved | TO FILL | TO FILL | TO FILL | TO FILL |

---
## Prompt 3: Summary of a document
**Original (weak):**
```
Summarise this document.
```
**Improved:**
```
Summarise the document below for a student in exactly 5 bullet points of at most 20 words each.
Keep every number exactly as written. Do not add any fact that is not in the document.
Finish with one line starting "Key requirement:".

Document:
{document}
```
**Checklist:** exactly 5 bullets / each 20 words or fewer / numbers exact / no added facts / ends with "Key requirement:" line.

| Version | Run 1 | Run 2 | Run 3 | Average /5 |
|---|---|---|---|---|
| Original | TO FILL | TO FILL | TO FILL | TO FILL |
| Improved | TO FILL | TO FILL | TO FILL | TO FILL |

---
## Prompt 4: Debugging help
**Original (weak):**
```
Fix my code.
```
**Improved:**
```
Here is my Python code and the exact error message.
1. Explain the cause in two sentences.
2. Show the smallest possible fix as a before/after snippet. Do not change anything unrelated.
3. Tell me one way to confirm the fix worked.

Code:
{code}

Error:
{error}
```
**Checklist:** cause is correct / explained in 2 sentences / minimal before-after fix / no unrelated changes / gives a way to confirm.

| Version | Run 1 | Run 2 | Run 3 | Average /5 |
|---|---|---|---|---|
| Original | TO FILL | TO FILL | TO FILL | TO FILL |
| Improved | TO FILL | TO FILL | TO FILL | TO FILL |

---
## Prompt 5: Slide outline
**Original (weak):**
```
Make slides about my project.
```
**Improved:**
```
Create a 7-slide outline for a 5-minute demo of my project: {project_description}.
Slide order: title, problem, solution workflow, live demo, testing results, improvement, responsible AI.
For each slide give a title, exactly 3 bullets of at most 12 words, and one line of speaker notes.
Use only these facts: {facts}
```
**Checklist:** exactly 7 slides in the given order / 3 bullets each / bullets 12 words or fewer / speaker note on each slide / no invented facts.

| Version | Run 1 | Run 2 | Run 3 | Average /5 |
|---|---|---|---|---|
| Original | TO FILL | TO FILL | TO FILL | TO FILL |
| Improved | TO FILL | TO FILL | TO FILL | TO FILL |
