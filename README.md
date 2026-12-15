# Reproducing data in "Cultural adaptation, perceived incentives, and job satisfaction of expatriate faculty: an empirical study of China and Kazakhstan" with a random number generator

**Summary**

- Every cell of the paper's supplementary dataset `survey_data_550.xlsx` (550 respondents × 44
  columns) is reproduced. The 42 response and demographic columns, 23,100 cells, equal the
  output of NumPy's legacy generator seeded with 888; the other two columns are a running ID
  and an attention-check column that is 2 in every row.
- One short program, seeded once, draws the columns in sheet order: a shuffled 275/275
  nationality split, `choice()` with round probabilities for gender, education, tenure and
  rank, normal draws for age and language, and for each of three scales one normal "latent"
  score per respondent plus a normal noise term per item, rounded to 1-5.
- The paper presents the file as its survey data: "data were collected from 550 expatriate
  faculty members working in universities in China and Kazakhstan" (Abstract). No simulation
  is mentioned.
- In the file, the three scales are uncorrelated (r = 0.014, 0.009 and −0.083), while the paper
  reports r = 0.41, 0.54 and 0.62. Table 1's category counts, Figure 1 and Figure 5 do not
  match the file either; one item, Q20, is one point higher for every Kazakhstani respondent.

**Paper.** Chunling Wang, Abay K. Duisenbayev, Zhan Zhou. "Cultural adaptation, perceived
incentives, and job satisfaction of expatriate faculty: an empirical study of China and
Kazakhstan." *Frontiers in Psychology* 2026; 17: 1781942, published 17 February 2026.
[doi:10.3389/fpsyg.2026.1781942](https://doi.org/10.3389/fpsyg.2026.1781942) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12953139).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.3389/fpsyg.2026.1781942](https://doi.org/10.3389/fpsyg.2026.1781942) and download its
   Supplementary material, `Data_Sheet_1.zip` (also listed on the
   [Europe PMC page](https://europepmc.org/article/PMC/PMC12953139)). It contains
   `survey_data_550.xlsx`, sheet `survey_data_550`, cells A1:AR551: a header row and 550
   respondent rows with columns `ID`, `Nationality`, `Gender`, `Age`, `Edu`, `Years`,
   `Language`, `Rank`, `Q8`-`Q21`, `AC1`, `Q22`-`Q42`. `survey_data_550.csv` in this repository
   is a transcription of that sheet, with a `sheet_row` column added (2-551).
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychology-2026-PMC12953139-10.3389--fpsyg.2026.1781942-expatriate-faculty-survey.git
   cd Frontiers-in-Psychology-2026-PMC12953139-10.3389--fpsyg.2026.1781942-expatriate-faculty-survey
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions. (`scipy`, `pymupdf` and `matplotlib` are only for `checks.py` and `make_overlays.py`.)
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
Nationality  550 of 550
Gender       550 of 550
Age          550 of 550
Edu          550 of 550
Years        550 of 550
Language     550 of 550
Rank         550 of 550
Q8           550 of 550
Q9           550 of 550
Q10          550 of 550
Q11          550 of 550
Q12          550 of 550
Q13          550 of 550
Q14          550 of 550
Q15          550 of 550
Q16          550 of 550
Q17          550 of 550
Q18          550 of 550
Q19          550 of 550
Q20          550 of 550
Q21          550 of 550
Q22          550 of 550
Q23          550 of 550
Q24          550 of 550
Q25          550 of 550
Q26          550 of 550
Q27          550 of 550
Q28          550 of 550
Q29          550 of 550
Q30          550 of 550
Q31          550 of 550
Q32          550 of 550
Q33          550 of 550
Q34          550 of 550
Q35          550 of 550
Q36          550 of 550
Q37          550 of 550
Q38          550 of 550
Q39          550 of 550
Q40          550 of 550
Q41          550 of 550
Q42          550 of 550
ID and AC1 (not generated: ID = 1-550, AC1 = 2): 1100 of 1100 cells as stated

23100 of 23100 generated cells reproduced (42 columns x 550 rows of survey_data_550.xlsx).
   ```
   Success is the last line `23100 of 23100 generated cells reproduced`, with exit status 0. It
   writes `compare.csv`: for every row and generated column, the published value, the
   generator's exact value before rounding, and their difference.
5. **Check it by hand, without this repository's code.** Paste into a Python session with NumPy:
   ```python
   import numpy as np
   rng = np.random.RandomState(888)
   nationality = np.array([1] * 275 + [2] * 275)
   rng.shuffle(nationality)
   gender = rng.choice([1, 2], 550, p=[0.48, 0.52])
   age = np.clip(rng.normal(39, 6, 550), 25, 55).astype(int)
   print("Nationality", nationality[:5])
   print("Gender     ", gender[:5])
   print("Age        ", age[:5])
   ```
   It prints
   ```
   Nationality [1 2 1 1 2]
   Gender      [1 1 2 2 2]
   Age         [37 38 45 38 44]
   ```
   These are cells B2:B6 (`Nationality` 1, 2, 1, 1, 2), C2:C6 (`Gender` 1, 1, 2, 2, 2) and D2:D6
   (`Age` 37, 38, 45, 38, 44) of the published sheet.

## Dataset

The Data availability statement says: "The original contributions presented in the study are
included in the article/Supplementary material, further inquiries can be directed to the
corresponding author." The supplementary file is `survey_data_550.xlsx`; it has no codebook.

The Methods describe the data as survey responses: "Using a snowball sampling method, bilingual
questionnaires (Chinese/Russian) were distributed via email and WeChat/WhatsApp work groups.
Data was collected from January to March 2024. A total of 600 questionnaires were returned." and
"After removing 50 invalid questionnaires that failed the attention check or showed patterned
responses, 550 valid samples were obtained (an effective rate of 91.7%)." (3.1 Participants and
procedure). Table 1 is titled "Sample demographic characteristics (N = 550)." The scales are a
Cultural Adaptation Scale, a Perceived Incentives Scale with "material incentives (four items,
e.g., salary, research funding) and psychological incentives (four items, e.g., academic
freedom, recognition of achievement)", and a Job Satisfaction Scale (3.2 Measurement
instruments). The analysis used "SPSS 26.0", "AMOS 24.0" and "the PROCESS macro for SPSS"
(3.4 Data analysis strategy). The Generative AI statement reads: "The author(s) declared that
Generative AI was not used in the creation of this manuscript."

A search of the article for "simulat", "synthetic", "seed", "hypothetical", "illustrat" and
"random" finds no disclosure: the only "random" is "item randomization" in the common method
bias section.

## Finding

The complete program below writes a sheet identical, cell for cell and in column order, to
`survey_data_550.xlsx`:

```python
import csv
import numpy as np

N = 550                                     # respondents, sheet rows 2-551
rng = np.random.RandomState(888)            # np.random.seed(888): one seed for the whole sheet

# Nationality: 275 x 1 (Chinese) and 275 x 2 (Kazakhstani), shuffled
nationality = np.array([1] * 275 + [2] * 275)
rng.shuffle(nationality)

# Gender: 1 or 2 with probabilities 0.48 / 0.52
gender = rng.choice([1, 2], N, p=[0.48, 0.52])

# Age: normal, mean 39, SD 6, clipped to 25-55, cut to a whole number
age = np.clip(rng.normal(39, 6, N), 25, 55).astype(int)

# Edu: 1, 2, 3 with probabilities 0.05 / 0.40 / 0.55
edu = rng.choice([1, 2, 3], N, p=[0.05, 0.40, 0.55])

# Years: 1-4 with probabilities 0.15 / 0.30 / 0.35 / 0.20
years = rng.choice([1, 2, 3, 4], N, p=[0.15, 0.30, 0.35, 0.20])

# Language: normal with mean 2 + 0.3 x Years and SD 1, rounded, clipped to 1-5
language = np.clip(np.round(rng.normal(2 + 0.3 * years, 1)), 1, 5).astype(int)

# Rank: 1-4 with probabilities 0.40 / 0.30 / 0.25 / 0.05
rank = rng.choice([1, 2, 3, 4], N, p=[0.40, 0.30, 0.25, 0.05])

# Likert items: one latent score per respondent for each scale, then for each item
# latent + noise, rounded and clipped to 1-5
items = {}

ca = rng.normal(3.5, 0.75, N)               # Q8-Q17: latent mean 3.5, SD 0.75
for i in range(8, 18):
    items[f"Q{i}"] = np.clip(np.round(ca + rng.normal(0, 0.75, N)), 1, 5).astype(int)

pi = rng.normal(3.6, 0.75, N)               # Q18-Q25: latent mean 3.6, SD 0.75
for i in range(18, 26):
    items[f"Q{i}"] = np.clip(np.round(pi + rng.normal(0, 0.72, N)), 1, 5).astype(int)

js = rng.normal(3.6, 0.75, N)               # Q26-Q42: latent mean 3.6, SD 0.75
for i in range(26, 43):
    items[f"Q{i}"] = np.clip(np.round(js + rng.normal(0, 0.70, N)), 1, 5).astype(int)

# Q20: one point more for Kazakhstani respondents, at most 5
items["Q20"] = np.where(nationality == 2, np.minimum(items["Q20"] + 1, 5), items["Q20"])

# Attention check AC1 is 2 for everyone; ID is 1-550
ac1 = np.full(N, 2)
ids = np.arange(1, N + 1)

# Write the sheet in the published column order
columns = {"ID": ids, "Nationality": nationality, "Gender": gender, "Age": age, "Edu": edu,
           "Years": years, "Language": language, "Rank": rank}
for i in range(8, 22):
    columns[f"Q{i}"] = items[f"Q{i}"]
columns["AC1"] = ac1
for i in range(22, 43):
    columns[f"Q{i}"] = items[f"Q{i}"]
with open("generated_survey_data_550.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(list(columns))
    for row in range(N):
        writer.writerow([int(columns[c][row]) for c in columns])
```

- **Demographics, 3,850 cells (7 columns).**
  - Nationality is exactly 275 × 1 and 275 × 2, in the order a NumPy `shuffle` gives.
  - Gender, Edu, Years and Rank are `choice()` draws with round probabilities:
    0.48 / 0.52; 0.05 / 0.40 / 0.55; 0.15 / 0.30 / 0.35 / 0.20; 0.40 / 0.30 / 0.25 / 0.05.
  - Age is normal (mean 39, SD 6), clipped to 25-55 and cut to an integer. Two respondents
    (sheet rows 390 and 509) get generated ages of 22.92 and 23.25 and appear as 25.
  - Language is normal with a mean that rises by 0.3 per Years category (2 + 0.3 × Years,
    SD 1), rounded to 1-5. It uses the rounded Years codes drawn just before it.
- **Likert items, 19,250 cells (35 columns).** Each scale has one normal latent score per
  respondent (mean 3.5 for Q8-Q17, 3.6 for Q18-Q25 and Q26-Q42; SD 0.75), and each item adds its
  own normal noise (SD 0.75, 0.72 and 0.70 for the three blocks) before rounding and clipping to
  1-5. The three latent scores are drawn independently of each other and of every demographic.
- **Q20, Kazakhstani rows.** After the items are drawn, Q20 is one point higher, capped at 5,
  for all 275 rows with Nationality 2. No other item depends on nationality.
- **ID and AC1** are not random: ID runs 1-550 and AC1 is 2 in every row.
- **Stream positions.** The columns use the stream in sheet order with no gaps: Nationality
  first, then Gender, Age, Edu, Years, Language, Rank, and the three item blocks (see Technical
  notes).
- The paper does not say that any of these values were simulated.

Run and check it as described in "How to reproduce".

## Published vs generated values

The first four and last two rows for 10 of the 42 generated columns (published, and generated
as printed); `compare.csv` has every cell.

<table>
<tr><th rowspan="2">Sheet row</th><th colspan="2">Nationality</th><th colspan="2">Gender</th><th colspan="2">Age</th><th colspan="2">Edu</th><th colspan="2">Years</th><th colspan="2">Language</th><th colspan="2">Rank</th><th colspan="2">Q8</th><th colspan="2">Q20</th><th colspan="2">Q42</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>2</td><td>1</td><td>1</td><td>1</td><td>1</td><td>37</td><td>37</td><td>3</td><td>3</td><td>4</td><td>4</td><td>4</td><td>4</td><td>2</td><td>2</td><td>2</td><td>2</td><td>4</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td>3</td><td>2</td><td>2</td><td>1</td><td>1</td><td>38</td><td>38</td><td>3</td><td>3</td><td>3</td><td>3</td><td>3</td><td>3</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td></tr>
<tr><td>4</td><td>1</td><td>1</td><td>2</td><td>2</td><td>45</td><td>45</td><td>3</td><td>3</td><td>3</td><td>3</td><td>2</td><td>2</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td>5</td><td>1</td><td>1</td><td>2</td><td>2</td><td>38</td><td>38</td><td>2</td><td>2</td><td>3</td><td>3</td><td>4</td><td>4</td><td>1</td><td>1</td><td>4</td><td>4</td><td>2</td><td>2</td><td>3</td><td>3</td></tr>
<tr><td colspan="21">sheet rows 6-549: see compare.csv</td></tr>
<tr><td>550</td><td>2</td><td>2</td><td>1</td><td>1</td><td>27</td><td>27</td><td>3</td><td>3</td><td>4</td><td>4</td><td>3</td><td>3</td><td>3</td><td>3</td><td>5</td><td>5</td><td>4</td><td>4</td><td>4</td><td>4</td></tr>
<tr><td>551</td><td>2</td><td>2</td><td>1</td><td>1</td><td>36</td><td>36</td><td>2</td><td>2</td><td>4</td><td>4</td><td>3</td><td>3</td><td>1</td><td>1</td><td>5</td><td>5</td><td>5</td><td>5</td><td>4</td><td>4</td></tr>
</table>

## Figure 1 and Figure 5 compared with the supplementary dataset

Figure 1 ("Boxplot comparison of core variables between Chinese and Kazakhstani teachers")
and Figure 5 ("U-shaped trajectory of job satisfaction over teaching tenure by academic rank")
plot statistics of the scale scores. Both are raster images in the article PDF. The overlays
read each published box edge, whisker end and plotted mean with an axis calibration taken from
the figure's own tick labels, and draw the same statistics recomputed from the file
(`make_overlays.py`, `figure_comparison.csv`). Scale scores are item means over Q8-Q17, Q18-Q25
and Q26-Q42; Rank codes 1-3 are taken as Lecturer/assistant, Associate professor and Professor
and Years codes 1-4 as <1, 1-3, 3-5 and >5 years (the file has no codebook).

| Figure | Plotted statistics read | Within ±0.01 of the file's | Median / max \|difference\| |
|---|---|---|---|
| 1 (box plots by nationality) | 30 (5 per box, 6 boxes) | 0 | 0.157 / 0.419 |
| 5 (mean job satisfaction by tenure and rank) | 15 (one marker hidden behind a text box) | 0 | 0.099 / 0.364 |

- **Figure 1 does not plot the file's values.** Four of its six upper whiskers end above 5.0,
  the maximum of a 1-5 scale (5.05, 5.40, 5.07 and 5.30); item means from the file cannot exceed 5.
  The file's boxes are taller (interquartile ranges 0.91-1.10 against 0.75-0.90 in the figure)
  and its lower whiskers reach 1.6-1.8, below the figure's axis.
- **Figure 5 does not plot the file's values.** The figure shows a dip at 1-3 years for every
  rank (overall 3.52). In the file the 1-3 year group has the highest mean job satisfaction,
  3.73, and the differences run from −0.364 (Professor, <1 year) to +0.357 (Associate professor,
  1-3 years).

## Figure overlays

Left: the figure as published. Right: the same figure with the statistics recomputed from
`survey_data_550.xlsx` in red (every cell of that file is reproduced by the generator).

![Fig. 1: published, and with the survey_data_550.xlsx values drawn on top](overlays/figure_1_overlay.png)

Fig. 1 of Wang et al. 2026 (CC BY 4.0), with the survey_data_550.xlsx values drawn on top.

![Fig. 5: published, and with the survey_data_550.xlsx values drawn on top](overlays/figure_5_overlay.png)

Fig. 5 of Wang et al. 2026 (CC BY 4.0), with the survey_data_550.xlsx values drawn on top.

## Supporting observations (`python checks.py`)

1. **The three scales are independent in the file.** Item correlations are 0.38-0.55 within
   Q8-Q17, Q18-Q25 and Q26-Q42, and −0.14 to 0.12 between blocks (mean −0.012).
2. **Table 1 does not match the file**, except for nationality (275 / 275). Gender: paper 269
   male / 281 female, file 252 / 298 (codes 1 / 2). Education: paper 83 / 230 / 237, file
   42 / 195 / 313. Rank: paper 198 / 231 / 98 / 23, file 235 / 138 / 135 / 42. Tenure: paper
   104 / 187 / 143 / 116, file 78 / 168 / 197 / 107. Age <30, 30-40, 41-50, >50: paper
   82 / 231 / 178 / 59, file 31 / 312 / 199 / 8.
3. **Table 2 does not match the file.** Means and SDs: paper 3.45 / 0.60, 3.58 / 0.67,
   3.61 / 0.63; file 3.52 / 0.73, 3.66 / 0.74, 3.60 / 0.72. Cronbach's α: paper 0.829, 0.804,
   0.877; file 0.891, 0.876, 0.942.
4. **The correlations in Tables 3 and 5 do not follow from the file.** CA-PI, CA-JS, PI-JS:
   paper 0.41, 0.54, 0.62 (p < 0.001); file 0.014, 0.009, −0.083. Age-Rank: paper 0.52, file
   0.001.
5. **Table 4: the nationality difference in the file comes from Q20.** Perceived incentives,
   Chinese vs Kazakhstani: paper 3.51 vs 3.65, t = −2.451, p = 0.015; file 3.59 vs 3.73,
   t = −2.135, p = 0.033. Material incentives (taken as Q18-Q21): paper t = −3.102, p = 0.002;
   file t = −2.967, p = 0.003. Cultural adaptation and job satisfaction show no difference in
   either.
6. **Q20 is the only item that differs by nationality**: +0.836 (Kazakhstani minus Chinese);
   the other 34 items are within 0.175. No Kazakhstani respondent has Q20 = 1, against 7 Chinese.
7. **Table 6's regressions do not follow from the file.** R² for Models 1-3: paper 0.053, 0.321,
   0.484; file 0.010, 0.010, 0.017.
8. **The "satisfaction dip" is not in the file.** Job satisfaction for <1, 1-3, >3 years: paper
   3.69, 3.48, 3.65; file 3.58, 3.73, 3.53.
9. **The attention check.** AC1 (the Methods' attention check, “Please select the ‘disagree’ option”) is 2 in
   all 550 rows; two ages are held at the lower bound 25 (generated 22.92 and 23.25).
10. **Figures 1 and 5**: 0 of 30 and 0 of 15 plotted statistics within 0.01 of the file's (see
    above).

## Not explained

- The paper's tables and figures are not computed from the shared file (observations 2-8 and the
  figure comparison). Which data they were computed from is not known.
- The stream ends after Q42; whatever produced Tables 1-9 and Figures 1-5 is not in it.
- The scale assignment of items (Q8-Q17, Q18-Q25, Q26-Q42) and the category codes are inferred
  from the item correlations and Table 1's order; the file has no codebook.
- Figures 3 (interaction plot) and 4 (heat map) also show job-satisfaction statistics; they were
  not compared.

## Open checks

- Whether a codebook, the questionnaire or another version of the dataset exists (the
  Supplementary material is described as including "detailed items"; only the spreadsheet was
  screened).
- No earlier version (preprint, thesis or conference paper) by these authors was searched for.
- Figure 5's Professor marker for >5 years is hidden behind the "Recovery Phase" box and was not
  read.

## Technical notes

- `stream_positions.py` lists the 32-bit words of the Mersenne Twister used by each step:
  Nationality's shuffle uses words 0-785, Gender 786-1885, Age 1886-3285, Edu 3286-4385, Years
  4386-5485, Language 5486-6857, Rank 6858-7957, and the three item blocks 7958-23361,
  23362-35913 and 35914-61037. A `choice(..., p=...)` draw uses one double (2 words) per value;
  the normal draws use NumPy's legacy polar method (2 doubles per attempt, 2 normals per
  accepted pair).
- The screen found the Age column as `numpy_legacy:normal:odd`, seed 888, normal-stream positions
  732-1281 (548 cells claimed; the two clipped ages were set aside). The odd alignment and the
  offset are the shuffle and the Gender draws: 786 words of shuffle and 1,100 words of Gender
  leave the normals starting on an odd double.
- Language and the item noise use `normal()` with an array mean or `latent + normal(0, sd)`; both
  equal mean + sd × the standard normal draw in floating point, and every cell agrees.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-12).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Data_Sheet_1.zip: survey_data_550.xlsx, column Age | `np.random.seed(888)`, then `np.random.random_sample()`, then `np.random.normal(39, 6, 1282)` | — | 732–1281 | 548 of 548 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `survey_data_550.csv` | the published sheet, transcribed, with its sheet row numbers |
| `replay.py` | regenerates the sheet with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated (exact) and difference for 42 columns × 550 rows |
| `checks.py` | the paper's statistics recomputed from the file |
| `stream_positions.py` | where each column sits in the generator's stream |
| `make_overlays.py` | reads Figures 1 and 5 from the article PDF and draws the file's statistics on them |
| `figure_comparison.csv` | each plotted statistic as read from the figure and as computed from the file |
| `overlays/` | the two overlay images |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python stream_positions.py
cd rngdetect_replay_kit && python replay.py
```

`make_overlays.py` needs the article PDF at `sources/10.3389--fpsyg.2026.1781942.pdf` (from the
DOI link above).

**Funding stated** (Funding). "The author(s) declared that financial support was not received for this work and/or its publication."
