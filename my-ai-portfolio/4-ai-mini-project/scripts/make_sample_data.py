"""Generate the synthetic sample dataset (data/attendance.csv). No real students."""
import random
from pathlib import Path

import pandas as pd

random.seed(46)

# (section, subject) -> (classes_held, remaining_classes)
PLAN = {
    ("A", "Mathematics"): (40, 24), ("A", "Physics"): (38, 22), ("A", "Chemistry"): (36, 20),
    ("B", "Mathematics"): (42, 20), ("B", "Physics"): (40, 10), ("B", "Chemistry"): (38, 18),
    ("C", "Mathematics"): (44, 16), ("C", "Physics"): (40, 20), ("C", "Chemistry"): (36, 24),
}
SECTIONS = ["A", "B", "C"]
rows = []
for s_idx in range(30):
    section = SECTIONS[s_idx // 10]
    sid = f"S{s_idx + 1:03d}"
    base = random.uniform(0.60, 0.98)
    for subject in ["Mathematics", "Physics", "Chemistry"]:
        held, rem = PLAN[(section, subject)]
        frac = min(1.0, max(0.3, base + random.uniform(-0.08, 0.08)))
        rows.append([sid, section, subject, held, min(held, round(held * frac)), rem])

df = pd.DataFrame(rows, columns=["student_id", "section", "subject", "classes_held",
                                 "classes_attended", "remaining_classes"])

def setrow(sid, subject, attended=None, held=None):
    m = (df.student_id == sid) & (df.subject == subject)
    if held is not None:
        df.loc[m, "classes_held"] = held
    if attended is not None:
        df.loc[m, "classes_attended"] = attended

setrow("S001", "Mathematics", attended=30)            # exactly 75% (40 held)
setrow("S002", "Mathematics", attended=24)            # 60%, needs 24 == remaining 24 (boundary, recoverable)
setrow("S003", "Mathematics", attended=28)            # 70%, needs 8
setrow("S011", "Physics", attended=18)                # 45%, needs 48 > remaining 10 (not recoverable)
setrow("S012", "Physics", attended=20)                # 50%, needs 40 > 10 (not recoverable)
setrow("S030", "Chemistry", held=0, attended=0)       # zero classes held (late-start subject)

assert (df.classes_attended <= df.classes_held).all()
assert len(df) >= 80
out = Path(__file__).resolve().parent.parent / "data" / "attendance.csv"
df.to_csv(out, index=False)
print(f"wrote {len(df)} rows to {out}")
