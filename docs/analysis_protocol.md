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

## 4. Robustness (suggested, once per module)
1. Rerun the key result without the fruit flagged by the Mahalanobis rule.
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
