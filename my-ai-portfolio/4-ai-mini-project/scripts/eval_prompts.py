"""Compare prompt v1 vs v2 on 10 test inputs with the real Groq API.

Run:  python scripts/eval_prompts.py
Needs GROQ_API_KEY (env or .env). Writes results/prompt_eval.md.

Each draft is generated ONCE (no retry, no fallback) so the pass rate shows how well
the raw prompt makes the model quote the exact numbers and keep a supportive tone.
"""
import os
import sys
import time
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import llm  # noqa: E402
import logic  # noqa: E402

load_dotenv(ROOT / ".env")
key = os.getenv("GROQ_API_KEY")
if not key:
    sys.exit("Set GROQ_API_KEY first.")

scored = logic.compute_attendance(logic.validate_dataframe(pd.read_csv(ROOT / "data" / "attendance.csv")))
risk = logic.at_risk_only(scored).sort_values(["classes_needed", "student_id"]).reset_index(drop=True)
picks = risk.iloc[[round(i * (len(risk) - 1) / 9) for i in range(10)]]  # 10 evenly spread inputs

lines = ["# Prompt evaluation (v1 vs v2)", "", f"Model: `{llm.MODEL}`; one attempt per message; 10 inputs x 2 message types.", ""]
summary = {}
for version in ("v1", "v2"):
    rows, passed = [], 0
    for _, r in picks.iterrows():
        facts = logic.row_facts(r)
        for kind in ("student_alert", "parent_message"):
            res = llm.generate_message(kind, facts, key, version=version, max_attempts=1, allow_fallback=False)
            passed += res.valid
            rows.append(f"| {r.student_id} {r.subject} | {kind} | needs {facts['classes_needed']} | "
                        f"{'PASS' if res.valid else 'FAIL'} | {'; '.join(res.problems) or '-'} |")
            time.sleep(1)
    summary[version] = passed
    lines += [f"## {version}: {passed}/20 passed", "", "| Record | Message | Exact number | Result | Problems |",
              "|---|---|---|---|---|", *rows, ""]
lines.insert(4, f"**Summary: v1 = {summary['v1']}/20, v2 = {summary['v2']}/20**\n")
out = ROOT / "results" / "prompt_eval.md"
out.write_text("\n".join(lines), encoding="utf-8")
print(open(out, encoding="utf-8").read())
