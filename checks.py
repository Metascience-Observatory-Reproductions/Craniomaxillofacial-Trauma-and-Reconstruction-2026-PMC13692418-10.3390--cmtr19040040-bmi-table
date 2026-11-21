"""Consistency checks that need no generator package (NumPy only; reads the two transcribed tables)."""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def read(path):
    return [r for r in csv.reader(open(path, encoding="utf-8"))]


t1 = read(next(HERE.glob("*-bmi-table.csv")))
t2 = read(HERE / "table2_outcomes.csv")
body1 = [r for r in t1[1:] if r[0].isdigit()]
body2 = [r for r in t2[1:] if r[0].isdigit()]
age = np.array([float(r[1]) for r in body1])
bmi = np.array([float(r[3]) for r in body1])
sex = [r[2] for r in body1]
print(f"rows: Table 1 {len(body1)}, Table 2 {len(body2)}")

rs = np.random.RandomState(7)
rs.normal(0.0, 1.0, 42)
gen = rs.normal(29.2, 3.2, 26)

print("\n1. Summaries printed in Table 1 / Results 3.1, recomputed from the 26 rows")
print(f"   age  printed 37.2 +- 6.0   recomputed {age.mean():.3f} +- {age.std(ddof=1):.3f}")
print(f"   BMI  printed 28.8 +- 3.5   recomputed {bmi.mean():.3f} +- {bmi.std(ddof=1):.3f}")
nm = sex.count("Male")
print(f"   male printed 17 (65.4%)  recomputed {nm} ({100 * nm / 26:.1f}%)")

print("\n2. Generated (unrounded) BMI: generating parameters vs the sample actually drawn")
print(f"   parameters 29.2 +- 3.2; the 26 draws have mean {gen.mean():.3f}, SD {gen.std(ddof=1):.3f}")
print("   (the printed 28.8 +- 3.5 is the sample statistic of these draws, not the parameters)")

print("\n3. Rounding of the printed BMI")
res = bmi - gen
print(f"   max |published - generated| = {np.abs(res).max():.4f}; all within 0.05: {bool((np.abs(res) <= 0.05).all())}")
ints = [(r[0], r[3], g) for r, g in zip(body1, gen) if "." not in r[3]]
print(f"   {len(ints)} cells are printed without a decimal point (trailing .0 dropped); generated values: "
      + ", ".join(f"case {c}: {g:.3f}" for c, _, g in ints))

print("\n4. Table 2: internal consistency of its derived columns")
c = lambda j: np.array([float(r[j]) for r in body2])
pre, post, gain, ahi0, ahi1, red = c(2), c(3), c(4), c(7), c(8), c(9)
print(f"   Airway Volume Gain = Post - Pre: max abs difference {np.abs(post - pre - gain).max():.1e}")
print(f"   Reduction (%) AHI = 100*(Pre-Post)/Pre: max abs difference {np.abs(100 * (ahi0 - ahi1) / ahi0 - red).max():.3f} (printed step 0.1)")
succ = sum(r[10] == "Yes" for r in body2)
cure = sum(r[11] == "Yes" for r in body2)
print(f"   Treatment Success Yes {succ}/26 (printed 25/26); OSA Cure Yes {cure}/26 (printed 22/26)")
print(f"   success rule (>=50% reduction and post AHI < 20): {int(((red >= 50) & (ahi1 < 20)).sum())}/26; cure rule (post AHI < 5): {int((ahi1 < 5).sum())}/26")

print("\n5. Do the other numeric columns follow seed 7's stream? Best |correlation| over every window of 26 draws")
z = np.random.RandomState(7).standard_normal(3000)
u = np.random.RandomState(7).random_sample(3000)
cols = {"Table 1 Age": age, "Table 1 BMI": bmi}
for j in range(1, 10):
    cols["Table 2 " + t2[0][j].replace("\n", " ")] = c(j)
for name, v in cols.items():
    best = max((abs(np.corrcoef(v, s[p:p + 26])[0, 1]), lab, p)
               for lab, s in (("normal", z), ("uniform", u)) for p in range(len(s) - 26))
    print(f"   {name:<40} best |r| = {best[0]:.3f} ({best[1]}, window start {best[2]})")

print("\n6. Gender pattern as a threshold on seed 7's uniform or normal draws (perfect split of male/female)")
g = np.array([s == "Male" for s in sex])
n = 0
for s in (u, z):
    for p in range(len(s) - 26):
        w = s[p:p + 26]
        for m in (g, ~g):
            n += w[m].max() < w[~m].min()
print(f"   windows with a perfect split among {2 * (3000 - 26) * 2} tested: {n}")

print("\n7. Saved rngdetect screens of the two tables (screen/)")
for f in ("screen_table1.json", "screen_table2.json"):
    d = json.load(open(HERE / "screen" / f))
    print(f"   {f}: {d['n_sequences']} sequences tested, {len(d['hits'])} hit(s)"
          + "".join(f"; {h['family']}: {h['generator']} seed {h['seed']} offset {h['offset']} n={h['n']}" for h in d["hits"]))
