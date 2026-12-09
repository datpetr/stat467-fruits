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
| `data/processed/clean_raw.csv` | 897 rows, original units | EDA, PCR (transform inside folds), profiles, upload |
| `data/processed/clean_z.csv` | P13 after Yeo-Johnson and z-score | tests and models |

## 2. Exact variables per method

| Method / test | Rows | Variables | Group / target | Compared |
|---|---|---|---|---|
| Univariate normality (Shapiro, Q-Q) | 897 | each of P13, raw and z | - | raw vs z |
| Mardia, Henze-Zirkler, Mahalanobis Q-Q | 897 | P13 as one vector | - | raw vs z |
| Box's M; Levene per variable | 897 | P13 (z) | `Class` | cultivar vs cultivar |
| VIF, correlation matrix | 897 | P13 | - | variable vs the others |
| One-sample T2 | random half vs other half (449) | MINOR_AXIS, MeanRR, MeanRG | - | half mean vs other half mean; shifted check |
| Two-sample T2 | DOKOL 204 vs SAFAVI 198 | P13 | `Class` | the two cultivars |
| MANOVA, permutation Pillai | 897 | P13 (z) | `Class` (7) | 7 mean vectors |
| ANOVA + eta2 | 897 | each of P13, one at a time | `Class` | cultivar vs cultivar |
| PCA | 897 | P13 (z) | - | component vs variable |
| PCR | 897 | P13 | target `MAJOR_AXIS` | k components vs OLS vs MINOR_AXIS alone |
| KMO, Bartlett, factor analysis | 897 | P13 (z) | - | varimax vs promax; 2, 3, 4 factors |
| LDA, QDA | 897 | P13 (z) | `Class` | models vs majority baseline and each other |
| Clustering | 897 | P13 (z) | none; ARI vs `Class` afterwards | k vs k; k-means vs Ward; clusters vs cultivars |
| CCA | 897 | A: MeanRR/RG/RB, StdDevRR/RG/RB; B: SkewRR/RG/RB, KurtosisRR/RG/RB | - | set A vs set B (up to 6 pairs) |

## 3. When assumptions fail (suggested decision table)

| Check | Pilot result | Suggested response | What it gives |
|---|---|---|---|
| Univariate normality | rejected 13/13 raw, 11/13 after Yeo-Johnson | judge by skew and Q-Q; do not choose a test by its p-value | - |
| Multivariate normality (Mardia, HZ) | rejected before and after | rely on n = 897 (smallest class 65) and the CLT for means; confirm mean tests with a permutation test | approximate p-values and CIs |
| Equal covariances (Box's M, Levene) | rejected for all pairs | Pillai's trace; separate-covariance T2; bootstrap CI within each group; classification judged by CV | CIs without the equal-covariance assumption |
| Outliers (Mahalanobis) | 15 raw, 11 transformed beyond chi-square 0.999 | keep; rerun key results without them | shows dependence |
| Collinearity | max abs(r) 0.977, VIF up to about 48 | PCA, PCR, factor analysis | - |
| p-values tiny because n is large | - | report effect sizes (eta2, Mahalanobis D, accuracy vs baseline) | practical size |
Permutation of group labels is valid when the groups are exchangeable under H0 (equal covariances); with unequal covariances prefer the bootstrap CI. Say on the slide: "assumption X fails (test, statistic); we therefore use Y and confirm with Z".

### 3b. Non-normality: which remedy, and why (decision rule)

Never choose a remedy from a normality test's p-value (with n = 897 it always rejects). Choose it from three things: **what is inferred**, **n against p and group sizes**, and **the shape** (skew, kurtosis, outliers from module 01).

| Situation | Primary method | Confirm with | Reasoning (keep this on the slide or in the conclusion file) |
|---|---|---|---|
| Inference about **means** (one-sample T2, CIs, two-sample T2, MANOVA), n large (smallest group 65, p = 13) and no heavy tails left | **CLT**: the sample mean is close to normal even if the data are not, so T2 and F tests are approximately valid | **Bootstrap CI** (resample fruit, 2000 times, `config.SEED`) | The CLT is about the distribution of the *mean*, not of the data. It needs enough fruit per group and no extreme tails; module 01 removed the tails (max abs skew 0.303). Agreement of the two methods is the evidence. |
| Means, but covariances differ between groups (Box's M rejects) | **Pillai's trace** and separate-covariance T2 | **Bootstrap** within each group | Equal-covariance is the assumption that matters more than normality for T2 and MANOVA; Pillai is the least sensitive to it. |
| A p-value for a **group difference** and groups are exchangeable under H0 | **Permutation test** (shuffle `Class`, 2000 times) | the parametric p-value | Needs no distribution at all, but shuffling labels also assumes equal spread; if covariances differ, report the bootstrap CI instead. |
| Small groups (below about 30 fruit, or below 10 fruit per variable) or heavy tails remain | **Bootstrap or permutation, not the CLT** | rerun without the 11 flagged fruit | The CLT needs large n; with little data the resampling methods are the safer default. |
| Outliers drive the result | rerun without `flagged_outliers.csv` fruit; robust estimate (MCD covariance) as a check | - | Shows whether the conclusion depends on a few fruit. |
| **Prediction** (LDA, QDA, PCR) | **Cross-validation** accuracy or RMSE (shuffled) | baseline, hold-out | Normality only matters for the model's formulas, not for its measured accuracy on unseen fruit. |
| **Description** (PCA, clustering) | none needed | stability (bootstrap ARI), parallel analysis | These methods make no distribution assumption. |
| **Maximum-likelihood models** (factor analysis, CCA tests) | principal-axis factoring; permutation or held-out check | - | The likelihood needs multivariate normality, so we confirm with a method that does not. |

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
| Is a mean vector equal to a reference? | one-sample T2 | MINOR_AXIS, MeanRR, MeanRG | MVN | CLT + bootstrap CI |
| Do 2 cultivars differ? | two-sample T2 | P13 | MVN, equal covariance | permutation or bootstrap |
| Do 7 cultivars differ? | MANOVA, Pillai | P13 by `Class` | MVN, equal covariance | CLT + permutation Pillai, eta2 |
| Which variables differ? | ANOVA + Bonferroni | each of P13 | normality | Kruskal-Wallis as a check |
| How many dimensions? | PCA + parallel analysis | P13 | none for description | - |
| Predict MAJOR_AXIS | PCR | P13 | linearity | CV is the evidence |
| Latent factors? | FA (ML, promax) | P13 | MVN, linear | principal axis as a check |
| Predict cultivar | LDA / QDA with CV | P13 | MVN, (un)equal covariance | CV accuracy is the evidence |
| Natural groups? | k-means, Ward | P13 | none | stability + ARI |
| Link between two variable sets? | CCA | A vs B | MVN, linear | permutation / held-out check |
