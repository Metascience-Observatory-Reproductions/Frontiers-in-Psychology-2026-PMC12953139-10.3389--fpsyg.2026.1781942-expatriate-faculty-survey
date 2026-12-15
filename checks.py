"""Consistency checks that need no generator: the paper's reported statistics recomputed
from survey_data_550.xlsx (transcribed in survey_data_550.csv).

Scale scores are item means. The items fall into three blocks that correlate within and not
between blocks (observation 1): Q8-Q17 (10 items), Q18-Q25 (8 items), Q26-Q42 (17 items).
The paper describes an 8-item Perceived incentives scale (four material and four psychological
items); the 8-item block Q18-Q25 is taken as Perceived incentives, Q18-Q21 as its material
dimension, Q8-Q17 as Cultural adaptation and Q26-Q42 as Job satisfaction. Category codes are
taken in the order of Table 1 (Gender 1 = male, 2 = female; Edu 1-3 = Bachelor's, Master's,
PhD; Years 1-4 = <1, 1-3, 3-5, >5; Rank 1-4 = Lecturer/assistant, Associate professor,
Professor, Other). The file has no codebook, so these mappings are assumptions.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "survey_data_550.csv", encoding="utf-8")))
D = {c: np.array([float(r[c]) for r in rows]) for c in rows[0]}
N = len(rows)
CA_I = [f"Q{i}" for i in range(8, 18)]
PI_I = [f"Q{i}" for i in range(18, 26)]
MAT_I = ["Q18", "Q19", "Q20", "Q21"]
JS_I = [f"Q{i}" for i in range(26, 43)]
ITEMS = CA_I + PI_I + JS_I
S = {k: np.mean([D[q] for q in v], axis=0) for k, v in
     {"CA": CA_I, "PI": PI_I, "MAT": MAT_I, "JS": JS_I}.items()}
nat = D["Nationality"]
n_obs = 0


def obs(text):
    global n_obs
    n_obs += 1
    print(f"\n{n_obs}. {text}")


def alpha(items):
    X = np.array([D[q] for q in items]).T
    k = X.shape[1]
    return k / (k - 1) * (1 - X.var(axis=0, ddof=1).sum() / X.sum(axis=1).var(ddof=1))


# 1 -------------------------------------------------------------------------------------
C = np.corrcoef(np.array([D[q] for q in ITEMS]))
blocks = [CA_I, PI_I, JS_I]
idx = {q: i for i, q in enumerate(ITEMS)}
within, between = [], []
for a in range(len(ITEMS)):
    for b in range(a + 1, len(ITEMS)):
        same = any(ITEMS[a] in bl and ITEMS[b] in bl for bl in blocks)
        (within if same else between).append(C[a, b])
obs("Item correlations: three blocks of items, independent of each other")
print(f"   within Q8-Q17, Q18-Q25, Q26-Q42: r = {min(within):.2f} to {max(within):.2f} "
      f"(mean {np.mean(within):.2f}, {len(within)} pairs)")
print(f"   between blocks: r = {min(between):.2f} to {max(between):.2f} "
      f"(mean {np.mean(between):.3f}, {len(between)} pairs)")

# 2 -------------------------------------------------------------------------------------
obs("Table 1 (sample characteristics) against the file's counts")
T1 = [("Gender", ["Male", "Female"], [269, 281]),
      ("Edu", ["Bachelor's", "Master's", "PhD"], [83, 230, 237]),
      ("Rank", ["Lecturer/assistant", "Associate professor", "Professor", "Other"], [198, 231, 98, 23]),
      ("Years", ["<1", "1-3", "3-5", ">5"], [104, 187, 143, 116])]
print("   Nationality: paper 275 / 275; file "
      f"{int((nat == 1).sum())} / {int((nat == 2).sum())}")
for col, labels, paper in T1:
    vals = sorted(set(D[col]))
    file_counts = [int((D[col] == v).sum()) for v in vals]
    print(f"   {col}: paper {paper} ({', '.join(labels)}); file codes {[int(v) for v in vals]}: {file_counts}")
age = D["Age"]
age_bins = [int((age < 30).sum()), int(((age >= 30) & (age <= 40)).sum()),
            int(((age >= 41) & (age <= 50)).sum()), int((age > 50).sum())]
print(f"   Age <30, 30-40, 41-50, >50: paper [82, 231, 178, 59]; file {age_bins}")

# 3 -------------------------------------------------------------------------------------
obs("Table 2 (M, SD, Cronbach's alpha) against the file")
T2 = {"CA": (3.45, 0.60, 0.829, CA_I), "PI": (3.58, 0.67, 0.804, PI_I), "JS": (3.61, 0.63, 0.877, JS_I)}
for k, (m, sd, a, it) in T2.items():
    print(f"   {k}: paper M {m:.2f} SD {sd:.2f} alpha {a:.3f}; file M {S[k].mean():.2f} "
          f"SD {S[k].std(ddof=1):.2f} alpha {alpha(it):.3f}")

# 4 -------------------------------------------------------------------------------------
obs("Tables 3 and 5 (correlations) against the file")
pairs = [("CA", "PI", 0.41), ("CA", "JS", 0.54), ("PI", "JS", 0.62)]
for a, b, p in pairs:
    r, pv = stats.pearsonr(S[a], S[b])
    print(f"   r({a}, {b}): paper {p:.2f} (p < 0.001); file {r:.3f} (p = {pv:.3f})")
for a, b, p in [("Age", "Rank", 0.52), ("Age", "Edu", 0.18), ("Edu", "Rank", 0.28)]:
    print(f"   r({a}, {b}): paper {p:.2f}; file {np.corrcoef(D[a], D[b])[0, 1]:.3f}")
for k, p in [("CA", 0.15), ("PI", 0.09), ("JS", 0.12)]:
    print(f"   r(Age, {k}): paper {p:.2f}; file {np.corrcoef(D['Age'], S[k])[0, 1]:.3f}")

# 5 -------------------------------------------------------------------------------------
obs("Table 4 (t-tests by nationality) against the file")
T4 = {"CA": (3.42, 3.48, -1.124, 0.262), "PI": (3.51, 3.65, -2.451, 0.015),
      "MAT": (3.44, 3.63, -3.102, 0.002), "JS": (3.58, 3.63, -0.871, 0.384)}
for k, (m1, m2, t, p) in T4.items():
    a, b = S[k][nat == 1], S[k][nat == 2]
    tt = stats.ttest_ind(a, b)
    print(f"   {k}: paper {m1:.2f} vs {m2:.2f}, t = {t}, p = {p}; file {a.mean():.2f} vs {b.mean():.2f}, "
          f"t = {tt.statistic:.3f}, p = {tt.pvalue:.3g}")

# 6 -------------------------------------------------------------------------------------
obs("Q20 is the only item that differs by nationality: one point added for Kazakhstani rows")
diffs = {q: D[q][nat == 2].mean() - D[q][nat == 1].mean() for q in ITEMS}
big = {q: d for q, d in diffs.items() if abs(d) > 0.3}
others = [abs(d) for q, d in diffs.items() if q != "Q20"]
print(f"   Kazakhstani minus Chinese item mean: Q20 {diffs['Q20']:+.3f}; other 34 items within "
      f"{max(others):.3f} of zero; items differing by more than 0.3: {sorted(big)}")
print(f"   Q20 = 1 among Kazakhstani respondents: {int(((nat == 2) & (D['Q20'] == 1)).sum())} "
      f"(among Chinese: {int(((nat == 1) & (D['Q20'] == 1)).sum())})")

# 7 -------------------------------------------------------------------------------------
obs("Table 6 (hierarchical regression, Model 3 R2 = 0.484) against the file")
y = S["JS"]
Xc = np.column_stack([np.ones(N), D["Gender"], D["Age"], D["Edu"], D["Rank"], D["Years"]])
for name, X, paper in [("Model 1 (controls)", Xc, 0.053),
                       ("Model 2 (+ CA)", np.column_stack([Xc, S["CA"]]), 0.321),
                       ("Model 3 (+ CA, PI)", np.column_stack([Xc, S["CA"], S["PI"]]), 0.484)]:
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    r2 = 1 - ((y - X @ beta) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    print(f"   {name}: paper R2 {paper:.3f}; file R2 {r2:.3f}")

# 8 -------------------------------------------------------------------------------------
obs("Section 4.4 tenure means (collapsed <1, 1-3, >3 years) against the file")
groups = {"<1": D["Years"] == 1, "1-3": D["Years"] == 2, ">3": D["Years"] >= 3}
paper = {"<1": 3.69, "1-3": 3.48, ">3": 3.65}
for g, m in groups.items():
    print(f"   {g}: paper M {paper[g]:.2f}; file M {y[m].mean():.2f} (n = {int(m.sum())})")
f, p = stats.f_oneway(*[y[m] for m in groups.values()])
print(f"   one-way F across the three groups in the file: F = {f:.2f}, p = {p:.3f} "
      f"(paper, two-way main effect: F(2, 541) = 6.21, p = 0.002)")

# 9 -------------------------------------------------------------------------------------
obs("Attention check and ages")
print(f"   AC1 ('Please select the disagree option') equals 2 in {int((D['AC1'] == 2).sum())} of {N} rows")
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
clipped = [(r["sheet_row"], float(r["Age_generated"])) for r in cmp_rows if float(r["Age_generated"]) < 25]
print(f"   Age range {int(age.min())}-{int(age.max())}; rows at 25: {int((age == 25).sum())}, of which "
      f"{len(clipped)} have a generated age below 25 (compare.csv: "
      + ", ".join(f"sheet row {s}: {g:.2f}" for s, g in clipped) + "), printed as 25")

# 10 ------------------------------------------------------------------------------------
obs("Figures 1 and 5 compared with the file (figure_comparison.csv, written by make_overlays.py)")
fc = list(csv.DictReader(open(HERE / "figure_comparison.csv", encoding="utf-8")))
for fig in ("1", "5"):
    r = [x for x in fc if x["figure"] == fig and x["published_read"]]
    d = [abs(float(x["file_minus_published"])) for x in r]
    ag = sum(int(x["agree_within_0.01"]) for x in r)
    print(f"   Figure {fig}: {ag} of {len(r)} plotted statistics within 0.01 of the file's; "
          f"|difference| median {np.median(d):.3f}, max {max(d):.3f}")
above5 = [x for x in fc if x["figure"] == "1" and float(x["published_read"]) > 5.0]
print(f"   Figure 1 whiskers drawn above 5.0, the scale maximum: {len(above5)} "
      f"({', '.join(x['group'] + ' ' + x['published_read'] for x in above5)})")
