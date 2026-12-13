# Analysis protocol for Date Fruit (suggested)

All of this is a recommendation. The instructor's requirements are in `docs/requirements_checklist.md`.

## 1. Variable sets and files

| Set | Variables |
|---|---|
| **P13** (continuous predictors) | MINOR_AXIS, MeanRR, MeanRG, MeanRB, StdDevRR, StdDevRG, StdDevRB, SkewRR, SkewRG, SkewRB, KurtosisRR, KurtosisRG, KurtosisRB |
| PCR target | `MAJOR_AXIS` (px) |
| Group / classification target | `Class` (BERHI 65, DEGLET 98, DOKOL 204, IRAQI 72, ROTANA 166, SAFAVI 199, SOGAY 94; SAFAVI has 198 after cleaning, because the removed fruit is a SAFAVI) |
| Discrete variable | `AREA` (not a predictor, because it is strongly related to the PCR target) |
| Left out (19) | see `src/datefruit/config.py`, `DROPPED`, with the reason for each |

| File | Content | Used by |
|---|---|---|
| `data/raw/dates.csv` | 898 x 35 original | module 01 only |
| `data/processed/clean_raw.csv` | 897 rows, original units, with `raw_row` | EDA, PCR, LDA, QDA (transform fitted inside each CV fold), profiles, upload |
| `data/processed/clean_z.csv` | P13 after Yeo-Johnson and z-score, with `raw_row` | tests and descriptive methods; **not** for cross-validation (the transform saw all rows) |

## 2. Exact variables per method

| Method / test | Rows | Variables | Group / target | Compared |
|---|---|---|---|---|
| Univariate normality (Shapiro, Q-Q) | **within each cultivar** | each of P13, raw and z | `Class` | raw vs z; cultivar vs cultivar |
| Mardia, Henze-Zirkler, Mahalanobis Q-Q | **within each cultivar** | P13 as one vector | `Class` | raw vs z |
| Box's M; Levene per variable | 897 | P13 (z) | `Class` | cultivar vs cultivar |
| VIF, correlation matrix | 897 | P13 | - | variable vs the others |
| Confidence intervals for a mean vector ($T^2$ and Bonferroni) | DOKOL 204 | MINOR_AXIS, MeanRR, MeanRG, original units | - | analytic vs bootstrap intervals |
| Two-sample $T^2$ | DOKOL 204 vs SAFAVI 198 | P13 | `Class` | the two cultivars |
| MANOVA; separate-covariance Wald with bootstrap | 897 | P13 (z) | `Class` (7) | 7 mean vectors |
| Welch ANOVA (Holm) + eta2 | 897 | each of P13, one at a time | `Class` | cultivar vs cultivar |
| PCA | 897 | P13 (z) | - | component vs variable |
| PCR | 897 | P13 (raw, transform in fold) | target `MAJOR_AXIS` | k components vs OLS **on the same transformed data** vs MINOR_AXIS alone |
| KMO, Bartlett, factor analysis | 897 | P13 (z) | - | varimax vs promax; 2, 3, 4 factors |
| LDA, QDA | 897 | P13 (raw, transform in fold) | `Class` | models vs majority baseline and each other |
| Clustering | 897 | P13 (z) | none; ARI vs `Class` afterwards | k vs k; k-means vs Ward; clusters vs cultivars |
| CCA | 897 | A: MeanRR/RG/RB, StdDevRR/RG/RB; B: SkewRR/RG/RB, KurtosisRR/RG/RB | - | set A vs set B (up to 6 pairs) |

## 3. When assumptions fail (suggested decision table)

| Check | Pilot result | Suggested response | What it gives |
|---|---|---|---|
| Univariate normality (within cultivar) | pooled max abs skew 0.30, but SAFAVI skew 1.73 and excess kurtosis 7.12; BERHI and IRAQI skew above 1 | judge by skew and Q-Q per cultivar; do not choose a test by its p-value | - |
| Multivariate normality (Mardia, HZ) | rejected in every cultivar | rely on group size (smallest 65) and the CLT for means; confirm with a bootstrap within each group | approximate p-values and CIs |
| Equal covariances (Box's M, Levene) | rejected (Box's M 4,739, df 546; Levene 12 of 13) | separate-covariance statistics with a null-centred bootstrap; Welch ANOVA; classification judged by CV | inference without the equal-covariance assumption |
| Outliers (Mahalanobis) | 15 raw, 11 transformed beyond chi-square 0.999 | keep; rerun key results without them | shows dependence |
| Collinearity | max abs(r) 0.977, VIF up to about 48 | PCA, PCR, factor analysis | - |
| p-values tiny because n is large | - | report effect sizes (eta2, Mahalanobis D, accuracy vs baseline) | practical size |
Do not use label permutation to rescue a mean test when covariances differ: with equal means but the BERHI and DOKOL covariances it rejected 34.5% of the time at a nominal 5% (sizes 204 and 65). Say on the slide: "assumption X fails (test, statistic); we therefore use Y and confirm with Z".

### 3b. Non-normality: which remedy, and why (decision rule)

Never choose a remedy from a normality test's p-value (with n = 897 it always rejects). Choose it from three things: **what is inferred**, **n against p and group sizes**, and **the shape** (skew, kurtosis, outliers from module 01).

| Situation | Primary method | Confirm with | Reasoning (keep this on the slide or in the conclusion file) |
|---|---|---|---|
| Inference about **means** (CIs, two-sample $T^2$, MANOVA) | **CLT**: the sample mean is close to normal even if the data are not | **Bootstrap within each group** (2000 times, `config.SEED`) | The CLT is about the distribution of the *mean*. Heavy tails remain inside some cultivars (SAFAVI), so the bootstrap check is required, not optional. |
| Means, but covariances differ between groups (they do) | **Separate-covariance $T^2$ / Wald** | **Null-centred bootstrap**: shift each group to a common mean, resample within the group, recompute the statistic | Keeps each group's own spread. Report classical MANOVA (with Pillai) as the course method. |
| A p-value for a **group difference** and groups are exchangeable under H0 (equal spread) | **Permutation test** (shuffle `Class`) | the parametric p-value | Only valid when spreads are equal, so not our case. |
| Small groups (below about 30 fruit, or below 10 fruit per variable) or heavy tails remain | **Bootstrap or permutation, not the CLT** | rerun without the 11 flagged fruit | The CLT needs large n; with little data the resampling methods are the safer default. |
| Outliers drive the result | rerun without `flagged_outliers.csv` fruit; robust estimate (MCD covariance) as a check | - | Shows whether the conclusion depends on a few fruit. |
| **Prediction** (LDA, QDA, PCR) | **Cross-validation** accuracy or RMSE (shuffled) | baseline, hold-out | Normality only matters for the model's formulas, not for its measured accuracy on unseen fruit. |
| **Description** (PCA, clustering) | none needed | stability (bootstrap ARI), parallel analysis | These methods make no distribution assumption. |
| **Maximum-likelihood models** (factor analysis, CCA tests) | principal-axis or minres factoring; permutation or held-out check | - | The likelihood needs multivariate normality, so we confirm with a method that does not. Held-out correlations show generalization, not significance. |

Order of use: (1) state the assumption that fails, with the test and statistic; (2) use the primary method from the table; (3) run the confirming method; (4) if they agree, report one and name the other; if they differ, report the more conservative result and say why.

## 4. Robustness (suggested, once per module)
1. Rerun the key result without the fruit flagged by the Mahalanobis rule. The flagged fruit are fixed once, in `data/processed/flagged_outliers.csv`, and removed with `preprocessing.drop_flagged(df)` (use it on a frame read from `clean_raw.csv` or `clean_z.csv`; 897 rows in, 886 out). Do not compute your own list. They are kept in the main analysis (D10).

   | raw_row | Class | squared Mahalanobis distance (limit 34.5) |
   |---|---|---|
   | 262 | DOKOL | 69.8 |
   | 242 | DOKOL | 61.3 |
   | 112 | DEGLET | 58.9 |
   | 622 | SAFAVI | 51.9 |
   | 544 | ROTANA | 42.9 |
   | 487 | ROTANA | 41.3 |
   | 831 | SOGAY | 39.8 |
   | 850 | SOGAY | 38.4 |
   | 192 | DOKOL | 38.2 |
   | 228 | DOKOL | 36.6 |
   | 321 | DOKOL | 36.1 |

   `raw_row` is the 0-based position in `data/raw/dates.csv`. The abnormal fruit removed in module 01 (raw row 615, SAFAVI) is separate and is not in this list.
2. Rerun without the abnormal fruit removed in module 01 vs with it kept (where it matters, e.g. PCR).
3. Note "conclusion unchanged / changed" in the conclusion file.

## 5. Test cheat sheet

| Question | Test | Variables | Assumes | If it fails |
|---|---|---|---|---|
| What is a cultivar's mean vector? | $T^2$ and Bonferroni confidence intervals | MINOR_AXIS, MeanRR, MeanRG | MVN | bootstrap intervals |
| Do 2 cultivars differ? | separate-covariance $T^2$ | P13 | large n | null-centred bootstrap |
| Do 7 cultivars differ? | MANOVA, Pillai | P13 by `Class` | MVN, equal covariance | separate-covariance Wald with bootstrap, eta2 |
| Which variables differ? | Welch ANOVA + Holm | each of P13 | large n | eta2 for size |
| How many dimensions? | PCA + parallel analysis | P13 | none for description | - |
| Predict MAJOR_AXIS | PCR | P13 | linearity | CV is the evidence |
| Latent factors? | FA (ML, promax) | P13 | MVN, linear | principal axis or minres as a check |
| Predict cultivar | LDA / QDA with CV | P13 | MVN, (un)equal covariance | CV accuracy is the evidence |
| Natural groups? | k-means, Ward | P13 | none | stability + ARI |
| Link between two variable sets? | CCA | A vs B | MVN, linear | permutation / held-out check |

## 6. Limitation for every module
The data have no tree, lot or imaging-batch identifier. All methods assume the fruit are independent; this cannot be checked, and results may not carry over to new batches. Write tiny p-values as bounds ("p < 0.001"), never 0.
