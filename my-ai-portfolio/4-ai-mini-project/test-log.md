# Test log

## A. Formula, validation and checks (automated, `pytest`)

Run: `python -m pytest -v` -> **33 passed, 0 failed** (run on 14 Dec 2026).

### A1. Formula - 5 hand-checked cases + 5 edge cases (10 test inputs)

Formula in code: `classes_needed = max(0, ceil((75*held - 100*attended) / 25)) = max(0, 3*held - 4*attended)`

| ID | held | attended | remaining | Expected % | Expected classes needed | Expected status | Hand check | Result |
|---|---|---|---|---|---|---|---|---|
| H1 | 40 | 28 | 20 | 70.0 | 8 | Recoverable | (28+8)/(40+8) = 36/48 = 0.75 | PASS |
| H2 | 45 | 33 | 15 | 73.33 | 3 | Recoverable | (33+3)/(45+3) = 36/48 = 0.75 | PASS |
| H3 | 40 | 20 | 10 | 50.0 | 40 | Not recoverable | (20+40)/(40+40) = 60/80; only 10 remain | PASS |
| H4 | 20 | 12 | 12 | 60.0 | 12 | Recoverable (boundary: needed = remaining) | 24/32 = 0.75 | PASS |
| H5 | 36 | 25 | 4 | 69.44 | 8 | Not recoverable | 33/44 = 0.75; attending all 4 gives 29/40 = 72.5% | PASS |
| E1 | 40 | 30 | 20 | 75.0 | 0 | OK (**exactly 75%**) | 30/40 = 0.75 | PASS |
| E2 | 0 | 0 | 40 | undefined | 0 | No classes held (**zero classes held**) | no division by zero | PASS |
| E3 | 40 | 29 | 20 | 72.5 | 4 | Recoverable | 33/44 = 0.75 | PASS |
| E4 | 30 | 30 | 10 | 100.0 | 0 | OK | - | PASS |
| E5 | 4 | 0 | 20 | 0.0 | 12 | Recoverable | 12/16 = 0.75 | PASS |

### A2. Other automated tests

| Test | Result |
|---|---|
| Brute force, held 0-60: result reaches 75% and result-1 does not (minimal) | PASS |
| Brute force: Recoverable <=> attending every remaining class reaches 75% | PASS |
| Wrong file (missing columns) -> clear error | PASS |
| Empty file / header-only file -> clear error | PASS |
| attended > held rejected | PASS |
| Non-numeric value rejected | PASS |
| Sample CSV: >= 80 rows, has exactly-75% row, zero-held row, recoverable and not-recoverable rows | PASS |
| Section facts (counts) computed by pandas match | PASS |
| Output check: exact number must appear; "8" not matched inside "80", "1.8" or "8.5" | PASS (3 tests) |
| Output check: threatening wording, [placeholders], contact details, empty text rejected | PASS (3 tests) |
| Fallback templates contain exact numbers for every at-risk row in the sample CSV | PASS |
| All 6 prompt files render with real facts, no unfilled `{}` | PASS (6 tests) |
| Prompt contains one record only, no CSV dump, no contact details | PASS |

### A3. App smoke test (Streamlit `AppTest`, Groq call mocked)

Sample CSV loads, metrics show 90 records / 32 below 75% / 23 recoverable / 9 not recoverable; single draft, HOD summary and "draft for all" ran with no errors. PASS

## B. Real LLM tests (run by you with a live key)

The automated tests above could not call the real Groq API. Run:

```
python scripts/eval_prompts.py
```

It writes `results/prompt_eval.md` with 10 inputs x 2 message types for prompt v1 and v2 (one attempt each, no fallback). Copy the pass counts here:

| Prompt version | Passed / 20 | Typical failures |
|---|---|---|
| v1 (before change) | 16 / 20 | 4 messages missed the exact classes_needed number (S006 Mathematics student alert needing 4, S015 Chemistry student alert needing 30, S011 Physics student alert and parent message needing 48) |
| v2 (after change)  | 20 / 20 | None |

Result: the change helped in this run (16/20 to 20/20). The test is small (one run, 20 messages per version), so repeat it before claiming a large improvement.
