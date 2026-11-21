# Reproducing data in "Maxillomandibular Advancement Guided by the Barcelona Line, a Facial Soft-Tissue Reference, in Patients with Obstructive Sleep Apnea: A Feasibility Study" with a random number generator

**Summary**

- All 26 body mass index (BMI) values in Table 1 (cases 1 to 26) are reproduced at their printed precision (26 of 26) by consecutive draws of NumPy's legacy normal generator, seed 7.
- Recipe: `np.random.seed(7)`, skip 42 draws, then `np.random.normal(29.2, 3.2, 26)` rounded to one decimal. The 26 values are draws 42 to 67 of that stream.
- The paper presents the column as patient data: Table 1 is "Baseline demographic and clinical characteristics of the study population" of "a retrospective cohort study", and it does not mention simulation or random generation.
- The BMI mean and SD printed in the paper (28.8 ± 3.5) are the sample statistics of these 26 draws (28.80 ± 3.50), not the generating parameters (29.2 ± 3.2).
- The Age and Gender columns of Table 1 and all of Table 2 were not matched to any generator.

## Paper

Hernández-Alfaro F, Cuevas-Nunez M, Duran-Valles F, Méndez-Manjón I, Giralt-Hernando M, Valls-Ontañón A. "Maxillomandibular Advancement Guided by the Barcelona Line, a Facial Soft-Tissue Reference, in Patients with Obstructive Sleep Apnea: A Feasibility Study". *Craniomaxillofacial Trauma & Reconstruction* 2026, 19(4), article 40. DOI: [10.3390/cmtr19040040](https://doi.org/10.3390/cmtr19040040). Europe PMC: [PMC13692418](https://europepmc.org/article/PMC/PMC13692418) (PMID 42924651).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 1 lists, for each of 26 cases, Age (years), Gender and BMI, with a last row "Overall cohort (n = 26)" giving 37.2 ± 6.0, "Male = 17 (65.4%)" and 28.8 ± 3.5. What the paper says about these values:

- Table 1 caption: "Baseline demographic and clinical characteristics of the study population." Footnote: "Values are presented as mean ± standard deviation unless otherwise indicated. Percentages are based on the total sample size (n = 26). BMI, body mass index."
- 2.1. Study Design and Ethical Approval: "This was a retrospective cohort study of adult patients with OSA treated with bimaxillary orthognathic surgery planned according to the BL protocol at the Maxillofacial Institute, Teknon Medical Center (Barcelona, Spain). Clinical and radiologic data were retrieved from the institutional database of consecutive cases operated between January of 2018 and December of 2020."
- 2.2. Study Population: "Demographic data (age, sex, and body mass index), dental classification (Angle class), and OSA severity at baseline were recorded for all subjects."
- 3.1. Study Population: "Twenty-six consecutive patients with OSA underwent MMA planned with the BL reference. The mean age was 37.2 ± 6.0 years, and 17 patients (65.4%) were male. Mean body mass index was 28.8 ± 3.5 kg/m2 (Table 1)."
- Data Availability Statement: "The data that support the findings of this study are available from the corresponding author upon reasonable request."

A search of the article text for simulation, random, synthetic, seed, hypothetical, illustrative and example found no statement that any of these values were generated; the only hit is a remark in the Discussion about future "randomized controlled designs".

## Finding

The complete generating program (Python, NumPy legacy generator):

```python
import numpy as np

np.random.seed(7)
np.random.normal(size=42)  # stream positions 0-41, discarded
bmi = np.round(np.random.normal(loc=29.2, scale=3.2, size=26), 1)
for case, value in enumerate(bmi, start=1):
    print(case, value)
```

- **Distribution and constants.** Normal with mean 29.2 and SD 3.2 (`29.2 + 3.2 * z`), one value per case, rounded to one decimal. Six cells are printed without a decimal point (cases 1, 10, 12, 18, 19, 23); their generated values are within 0.05 of the integer, so these are the values 31.0, 30.0, 30.0, 33.0, 28.0 and 28.0 with the trailing zero dropped.
- **Stream positions.** Cases 1 to 26 are draws 42 to 67 of the seed-7 normal stream, in row order. The PDF screen had flagged cases 6 to 26 (draws 47 to 67, 21 values); this review extends the match to cases 1 to 5 (draws 42 to 46), which are also reproduced.
- **Derived columns.** None involve BMI. The summary row (28.8 ± 3.5) agrees with the mean and SD of the 26 printed values and of the 26 generated values.
- **What the paper says.** It presents the values as recorded patient data and does not say they were simulated.

Run `python replay.py`. It prints the largest difference and ends with `26 of 26 BMI cells reproduced.`

## Published vs generated values

Built from `compare.csv`. The printed value is the generated value rounded to one decimal; the largest unrounded difference over all 26 cells is 0.048.

<table>
<tr><th>Case Nº</th><th>BMI, published</th><th>BMI, generated (rounded as printed)</th><th>BMI, generated (unrounded, truncated)</th></tr>
<tr><td>1</td><td>31</td><td>31.0</td><td>31.01779</td></tr>
<tr><td>2</td><td>26.8</td><td>26.8</td><td>26.79092</td></tr>
<tr><td>3</td><td>23.7</td><td>23.7</td><td>23.73331</td></tr>
<tr><td>4</td><td>23.4</td><td>23.4</td><td>23.43008</td></tr>
<tr><td>5</td><td>30.4</td><td>30.4</td><td>30.42598</td></tr>
<tr><td colspan="4">cases 6 to 21: see <code>compare.csv</code></td></tr>
<tr><td>22</td><td>34.6</td><td>34.6</td><td>34.63851</td></tr>
<tr><td>23</td><td>28</td><td>28.0</td><td>27.97304</td></tr>
<tr><td>24</td><td>26.4</td><td>26.4</td><td>26.35245</td></tr>
<tr><td>25</td><td>25.4</td><td>25.4</td><td>25.38050</td></tr>
<tr><td>26</td><td>25.8</td><td>25.8</td><td>25.83994</td></tr>
</table>

## Supporting observations

`python checks.py` prints all of these.

1. Table 1's summaries recompute from the transcribed rows: age 37.200 ± 6.023, BMI 28.792 ± 3.503, 17 of 26 male (65.4%).
2. The 26 unrounded generated values have mean 28.796 and SD 3.504, matching the printed 28.8 ± 3.5. The generating parameters (29.2, 3.2) differ from the printed summary.
3. The largest |published − generated| is 0.0475, below the 0.05 rounding half-step, for all 26 cells. The saved detector output (`screen/screen_table1.json`) reports the column's match at 116 bits of evidence beyond chance (log10 of the chance probability −35).
4. Table 2's derived columns are internally consistent: Airway Volume Gain equals Post minus Pre (difference 3.6e-15), the AHI reduction equals 100 × (Pre − Post) / Pre within 0.048, and the success and cure counts (25/26, 22/26) follow from the stated rules.
5. Searching every window of 26 draws in the first 3,000 normal and uniform draws of seed 7 for the other numeric columns gives best |r| between 0.62 and 0.82. The BMI column gives 1.000. The Gender pattern as a threshold on those draws has 0 perfect splits in 11,896 windows.
6. The detector run on all numeric columns of Table 2 (35 sequences) found no match (`screen/screen_table2.json`; CPU screen without `--deep`).

## Not explained

- **Draws 0 to 41** of the seed-7 stream are not matched to any published value. Because BMI begins at draw 42, a program drew something before it; what, if anything, is unknown.
- **Age and Gender** (Table 1) were not matched to the seed-7 stream (checks 5 and 6) or to any generator in the (CPU, non-deep) screen. The age column's mean recomputes to 37.200, equal to the printed 37.2.
- **All of Table 2** found no match under the screen's generators; only its internal consistency was checked (check 4).
- Possible explanations, none verified: the BMI column is a placeholder or illustrative column left in the table; BMI was generated for a purpose not described in the paper; or recorded values coincide with the generator output (check 3 gives the chance level of that for this column).

## Open checks

- Whether the authors' institutional database holds BMI values for these patients, and whether they equal the printed ones.
- Whether an earlier version of this work (thesis, preprint or conference abstract) has a Table 1 with different BMI values. None was searched for.
- The screen was run on CPU without the `--deep` options; a deeper screen of Age and Table 2 columns could be run.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access PDF screen, 2026-11-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- `np.random.seed(7)` seeds the Mersenne Twister of the legacy `RandomState`. `normal(loc, scale)` there is `loc + scale * z`, with `z` from the polar (Marsaglia) method, which produces draws in pairs. Skipping 42 draws (an even number, 21 pairs) leaves no cached value, so the BMI draws start on a pair boundary: the detector's name for this is `numpy_legacy:normal:even`.
- `RandomState(7).standard_normal(68)[42:68]` gives the same z values as the recipe above; `replay.py` uses `rs.normal(0.0, 1.0, 42)` then `rs.normal(29.2, 3.2, 26)`.
- The constants 29.2 and 3.2 are the roundest parameters that reproduce every printed value; the screen's own least-squares fit was 29.197 + 3.199 z.

## Related reproductions

None. The six authors of this paper do not appear on any other flagged paper in the screen folders.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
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
| F1B1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13692418.1/PMC13692418.1.pdf [page 6], column 'p6 col@x510 y129' | `np.random.seed(7)`, then `np.random.normal(29.2, 3.2, 68)` | — | 47–67 | 21 of 21 |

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
| `Craniomaxillofacial-Trauma-and-Reconstruction-2026-PMC13692418-10.3390--cmtr19040040-bmi-table.csv` | Table 1 transcribed from the article XML (Case Nº, Age, Gender, BMI, summary row) |
| `table2_outcomes.csv` | Table 2 transcribed the same way, used by `checks.py` |
| `replay.py` | regenerates the BMI column with NumPy and compares every cell; exits non-zero on a mismatch |
| `compare.csv` | written by `replay.py`: published, generated, diff |
| `checks.py` | the supporting observations above |
| `screen/` | the two table CSVs given to the detector and its saved output |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (funding statement). "This research received no external funding."
