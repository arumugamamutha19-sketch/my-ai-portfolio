# Prompt evaluation (v1 vs v2)

Model: `openai/gpt-oss-120b`; one attempt per message; 10 inputs x 2 message types.

**Summary: v1 = 16/20, v2 = 20/20**

## v1: 16/20 passed

| Record | Message | Exact number | Result | Problems |
|---|---|---|---|---|
| S006 Mathematics | student_alert | needs 4 | FAIL | missing the exact value 4 (classes_needed) |
| S006 Mathematics | parent_message | needs 4 | PASS | - |
| S025 Mathematics | student_alert | needs 4 | PASS | - |
| S025 Mathematics | parent_message | needs 4 | PASS | - |
| S003 Mathematics | student_alert | needs 8 | PASS | - |
| S003 Mathematics | parent_message | needs 8 | PASS | - |
| S011 Chemistry | student_alert | needs 10 | PASS | - |
| S011 Chemistry | parent_message | needs 10 | PASS | - |
| S025 Physics | student_alert | needs 12 | PASS | - |
| S025 Physics | parent_message | needs 12 | PASS | - |
| S030 Physics | student_alert | needs 16 | PASS | - |
| S030 Physics | parent_message | needs 16 | PASS | - |
| S021 Chemistry | student_alert | needs 20 | PASS | - |
| S021 Chemistry | parent_message | needs 20 | PASS | - |
| S022 Chemistry | student_alert | needs 24 | PASS | - |
| S022 Chemistry | parent_message | needs 24 | PASS | - |
| S015 Chemistry | student_alert | needs 30 | FAIL | missing the exact value 30 (classes_needed) |
| S015 Chemistry | parent_message | needs 30 | PASS | - |
| S011 Physics | student_alert | needs 48 | FAIL | missing the exact value 48 (classes_needed) |
| S011 Physics | parent_message | needs 48 | FAIL | missing the exact value 48 (classes_needed) |

## v2: 20/20 passed

| Record | Message | Exact number | Result | Problems |
|---|---|---|---|---|
| S006 Mathematics | student_alert | needs 4 | PASS | - |
| S006 Mathematics | parent_message | needs 4 | PASS | - |
| S025 Mathematics | student_alert | needs 4 | PASS | - |
| S025 Mathematics | parent_message | needs 4 | PASS | - |
| S003 Mathematics | student_alert | needs 8 | PASS | - |
| S003 Mathematics | parent_message | needs 8 | PASS | - |
| S011 Chemistry | student_alert | needs 10 | PASS | - |
| S011 Chemistry | parent_message | needs 10 | PASS | - |
| S025 Physics | student_alert | needs 12 | PASS | - |
| S025 Physics | parent_message | needs 12 | PASS | - |
| S030 Physics | student_alert | needs 16 | PASS | - |
| S030 Physics | parent_message | needs 16 | PASS | - |
| S021 Chemistry | student_alert | needs 20 | PASS | - |
| S021 Chemistry | parent_message | needs 20 | PASS | - |
| S022 Chemistry | student_alert | needs 24 | PASS | - |
| S022 Chemistry | parent_message | needs 24 | PASS | - |
| S015 Chemistry | student_alert | needs 30 | PASS | - |
| S015 Chemistry | parent_message | needs 30 | PASS | - |
| S011 Physics | student_alert | needs 48 | PASS | - |
| S011 Physics | parent_message | needs 48 | PASS | - |
