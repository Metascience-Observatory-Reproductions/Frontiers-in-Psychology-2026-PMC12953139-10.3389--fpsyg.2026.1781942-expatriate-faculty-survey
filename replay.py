"""Regenerate every cell of survey_data_550.xlsx (the paper's supplementary dataset) from
NumPy's legacy generator seeded with 888, and compare each cell with the published value.

One program, seeded once, draws the columns in sheet order. For each generated cell,
compare.csv holds the published value, the generator's exact value before rounding
(`generated`) and their difference. A cell counts as reproduced only if applying the
column's rule (choice: the value itself; Age: int(); Likert items: round() then clip to
1-5) gives exactly the published value. Exits 1 on any mismatch.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 550

# ---- the generating program (same as the README's Finding code, keeping raw values) ----
rng = np.random.RandomState(888)

nationality = np.array([1] * 275 + [2] * 275)          # 275 Chinese, 275 Kazakhstani
rng.shuffle(nationality)                                 # shuffled in place
gender = rng.choice([1, 2], N, p=[0.48, 0.52])
age_raw = rng.normal(39, 6, N)
age = np.clip(age_raw, 25, 55).astype(int)
edu = rng.choice([1, 2, 3], N, p=[0.05, 0.40, 0.55])
years = rng.choice([1, 2, 3, 4], N, p=[0.15, 0.30, 0.35, 0.20])
language_raw = rng.normal(2 + 0.3 * years, 1)
language = np.clip(np.round(language_raw), 1, 5).astype(int)
rank = rng.choice([1, 2, 3, 4], N, p=[0.40, 0.30, 0.25, 0.05])

SCALES = [  # (items, latent mean, latent sd, item noise sd)
    (['Q8', 'Q9', 'Q10', 'Q11', 'Q12', 'Q13', 'Q14', 'Q15', 'Q16', 'Q17'], 3.5, 0.75, 0.75),
    (['Q18', 'Q19', 'Q20', 'Q21', 'Q22', 'Q23', 'Q24', 'Q25'], 3.6, 0.75, 0.72),
    (['Q26', 'Q27', 'Q28', 'Q29', 'Q30', 'Q31', 'Q32', 'Q33', 'Q34', 'Q35', 'Q36', 'Q37',
      'Q38', 'Q39', 'Q40', 'Q41', 'Q42'], 3.6, 0.75, 0.70),
]
raw, gen = {}, {}
for items, mean, sd, noise_sd in SCALES:
    latent = rng.normal(mean, sd, N)
    for q in items:
        raw[q] = latent + rng.normal(0, noise_sd, N)
        gen[q] = np.clip(np.round(raw[q]), 1, 5).astype(int)
# Q20: one point added for Kazakhstani respondents (nationality 2), capped at 5
gen['Q20'] = np.where(nationality == 2, np.minimum(gen['Q20'] + 1, 5), gen['Q20'])
raw['Q20'] = np.where(nationality == 2, raw['Q20'] + 1, raw['Q20'])

gen.update(Nationality=nationality, Gender=gender, Age=age, Edu=edu, Years=years,
           Language=language, Rank=rank)
raw.update(Nationality=nationality, Gender=gender, Age=age_raw, Edu=edu, Years=years,
           Language=language_raw, Rank=rank)
CONSTANT = {'ID': np.arange(1, N + 1), 'AC1': np.full(N, 2)}   # not drawn from the generator

# ---- compare with the published sheet --------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'survey_data_550.csv', encoding='utf-8')))
assert len(rows) == N
columns = [c for c in rows[0] if c not in ('sheet_row', 'ID', 'AC1')]
out, ok, bad = [], 0, []
for i, r in enumerate(rows):
    rec = {'sheet_row': r['sheet_row'], 'ID': r['ID']}
    for c in columns:
        pub = int(r[c])
        g = float(raw[c][i])
        d = pub - g
        rec[f'{c}_published'] = pub
        rec[f'{c}_generated'] = repr(g)
        rec[f'{c}_diff'] = '0' if d == 0 else f'{d:.2e}'
        if pub == int(gen[c][i]):
            ok += 1
        else:
            bad.append((r['sheet_row'], c, pub, int(gen[c][i])))
    out.append(rec)
with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

const_ok = sum(int(r[c]) == int(CONSTANT[c][i]) for i, r in enumerate(rows) for c in CONSTANT)
for c in columns:
    n_ok = sum(int(r[c]) == int(gen[c][i]) for i, r in enumerate(rows))
    print(f'{c:12s} {n_ok} of {N}')
print(f'ID and AC1 (not generated: ID = 1-550, AC1 = 2): {const_ok} of {2 * N} cells as stated')
for b in bad[:20]:
    print('MISMATCH sheet row %s column %s: published %s, generated %s' % b)
print(f'\n{ok} of {len(columns) * N} generated cells reproduced '
      f'({len(columns)} columns x {N} rows of survey_data_550.xlsx).')
sys.exit(0 if ok == len(columns) * N and const_ok == 2 * N else 1)
