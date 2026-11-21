"""Regenerate the BMI column of Table 1 with NumPy only and compare every cell.

The published BMI values of cases 1-26 equal np.random.seed(7); 42 discarded normal draws;
then np.random.normal(29.2, 3.2, 26), rounded to one decimal. Writes compare.csv and exits
non-zero unless every BMI cell equals the generated value rounded as printed.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = next(HERE.glob("*-bmi-table.csv"))

rs = np.random.RandomState(7)          # same stream as np.random.seed(7)
rs.normal(0.0, 1.0, 42)                # draws 0-41: not matched to anything (see README)
bmi = rs.normal(29.2, 3.2, 26)         # draws 42-67 -> Table 1 cases 1-26

rows = [r for r in csv.DictReader(open(CSV, encoding="utf-8")) if r["Case Nº"].isdigit()]
assert len(rows) == 26

out, ok = [], 0
for r, g in zip(rows, bmi):
    pub = float(r["BMI"])
    d = pub - g
    match = round(float(g), 1) == pub          # printed value = round(generated, 1)
    ok += match
    out.append({"Case Nº": r["Case Nº"], "BMI_published": r["BMI"], "BMI_generated": repr(float(g)),
                "BMI_diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"largest |published - generated| = {max(abs(float(o['BMI_diff'])) for o in out):.3f} (printed step 0.1)")
print(f"{ok} of {len(rows)} BMI cells reproduced.")
sys.exit(0 if ok == len(rows) else 1)
