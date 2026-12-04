# Assumption checks, transformations and league grouping

Status: exploratory checks run by Petr on `clean_z.csv` (3,394 rows). They are
not module results yet. Each module reruns its own part in its notebook.

Data: the 15 behaviour z-scores (`config.BEHAVIOUR_VARS`) and `LeagueIndex` 1-8.
Sections 1 and 2 use the former four groups (1-2, 3-4, 5-6, 7-8); sections 4-6
lead to `config.LEAGUE_VARS` (13 variables) and the seven groups given by
`preprocessing.league_group`. CCA uses leagues 1-7 and rows without imputed
background (n = 3,327).

## 1. Assumptions per method

### PCA (modules 04a, 04b)

| Assumption | Check | Result | Verdict |
|---|---|---|---|
| Enough rows | n / p | 226 (rule: at least 10) | met |
| Variables correlated | KMO; Bartlett | KMO 0.704; chi2 = 35,129, df 105; 38% of pairs with abs(r) > 0.3 | met |
| Linear relations | Pearson vs Spearman, 105 pairs | max abs difference 0.03, mean 0.008 | met |
| No influential outliers | PCA without the 47 outliers (Mahalanobis, chi2 0.999) | PC1 35.9% vs 35.5%; cosine of PC1-4 loadings 1.00 | met |

Result: parallel analysis and Kaiser both keep 4 components, 67.3% of the variance.

### PCR: LeagueIndex on PC1-3 (module 04a)

| Assumption | Check | Result | Verdict |
|---|---|---|---|
| No collinearity | correlation of PC scores | max 4e-16 (APM has VIF 31 before PCA) | met |
| Linear mean | RESET | F = 0.0, p = 0.92 | met |
| Constant variance | Breusch-Pagan | LM = 52.6, p = 2.3e-11 | not met; HC3 t-values -67.3 / -13.6 / -8.5 vs OLS -64.6 / -13.7 / -8.4 |
| Normal residuals | Jarque-Bera | 11.8, p = 0.003; skew -0.14, kurtosis 3.00 | rejected only because n is large |

Result: R2 = 0.566 (CV R2 0.563 with 3 components). Mean residual rises from
-1.48 in league 1 to +1.27 in league 8: predictions are pulled to the middle,
because the ordered league is treated as a number. 3 predictions are outside 1-8.

### LDA and QDA, four groups (modules 05a, 05b)

| Assumption | Check | Result | Verdict |
|---|---|---|---|
| Groups larger than p = 15 | group sizes | 514 / 1,364 / 1,426 / 90 | met |
| Normal within groups | Mardia kurtosis z | 15.0 / 24.9 / 12.6 / -0.6; skewness test rejects in all 4 | not met |
| Equal covariances (LDA) | Box's M | p = 5e-205; rejects in 100% of balanced samples of 90 per group | not met |
| Collinearity | condition number of R | 310 | acceptable |
| Enough rows for QDA | parameters per group | 135 (15 means + 120 covariances); GM-Pro has 90 rows | needs regularization |

Robustness (10-fold stratified CV accuracy):

| Variant | Accuracy |
|---|---|
| LDA, all rows | 66.4% (balanced 60.1%; majority baseline 42.0%) |
| LDA without the 47 outliers | 66.1% |
| LDA without the 3 zero-inflated variables | 64.9% |
| LDA without APM | 66.8% |
| LDA on 4 PC scores | 65.5% |
| QDA, reg_param 0.1: all rows / no outliers | 65.4% / 65.2% |

Verdict: the failed assumptions do not change the accuracy. LDA is enough; QDA
does not beat it.

### Clustering (module 06)

| Check | Result |
|---|---|
| Hopkins statistic (0.5 = no structure) | 0.728 |
| Scaling | all 15 standardized |
| Correlated block | APM, NumberOfPACs, ActionLatency, SelectByHotkeys: abs(r) 0.68-0.87, speed is counted several times |

| Input | Silhouette k = 2 / 3 / 4 | ARI k = 2 vs four groups |
|---|---|---|
| 15 z-scores | 0.197 / 0.168 / 0.135 | 0.198 |
| 4 PC scores | 0.291 / 0.266 / 0.231 | 0.200 |
| 15 z-scores without outliers | 0.197 / 0.169 / 0.135 | 0.198 |

Verdict: weak clusters. The best split is k = 2 (fast vs slow players). It is
stable but matches league only weakly.

### CCA, behaviour vs background (module 07)

| Assumption | Check | Result | Verdict |
|---|---|---|---|
| Enough rows | n / (p + q) | 185 | met |
| Background not collinear | correlations | -0.21, -0.03, 0.45; skew after transform 0.04, 0.05, -0.01 | met |
| Multivariate normal | Mardia kurtosis z, behaviour set | 29.9 | not met: Wilks chi2 p-values are approximate |
| Linear first pair | Pearson vs Spearman | 0.466 vs 0.449 | met |
| Significance without normality | permutation test, 200 permutations | observed r1 0.466, largest permuted 0.122, p < 0.005 | met |

## 2. Can a transformation make the parametric assumptions hold?

Seven versions of the 15 variables were compared. Kurtosis ratio is Mardia
b2 / p(p+2) per group (1 = normal); groups in the order 1-2, 3-4, 5-6, 7-8.

| Variant | Max excess kurtosis, single variables | Kurtosis ratio | Mardia kurtosis z | Box's M p |
|---|---|---|---|---|
| A: raw, scaled only | 45.6 | 1.90 / 1.66 / 1.78 / 1.10 | 115 / 137 / 166 / 5 | 0 |
| B: Yeo-Johnson per variable (`clean_z`) | 0.42 | 1.12 / 1.12 / 1.06 / 0.99 | 15 / 25 / 13 / -0.6 | 5e-205 |
| C: Yeo-Johnson with the 15 lambdas fitted jointly | 1.86 | 1.12 / 1.15 / 1.08 / 1.00 | 16 / 31 / 18 / -0.2 | 4e-161 |
| D: rank normal scores (Blom) | 0.58 | 1.11 / 1.11 / 1.06 / 1.00 | 14 / 24 / 14 / -0.2 | 2e-220 |
| E: B without the 3 zero-inflated variables | 0.42 | 1.17 / 1.20 / 1.11 / 1.00 | 18 / 34 / 20 / -0.1 | 5e-192 |
| F: B without the 47 outliers | 0.24 | 1.08 / 1.07 / 1.02 / 0.97 | 10 / 15 / 5 / -1.7 | 3e-172 |
| G: 4 PC scores | -0.17 | 1.02 / 0.93 / 0.93 / 1.01 | 0.6 / -4.4 / -4.6 / 0.2 | 8e-27 |

Findings:

1. Yeo-Johnson brings within-group kurtosis from up to 90% above normal to
   6-12% above. No other transformation does better.
2. No transformation gives equal covariances. Higher leagues vary less:
   ln det of the GM-Pro covariance is 3.03 below the pooled one. This is a
   property of the data, not of the scale.
3. The rejections are not only a large-sample effect: with 90 rows per group
   (200 draws) Mardia fails in at least one group and Box's M rejects in 100%.
4. The 4 PC scores come closest to the assumptions.

Decision: keep `clean_z`. Use tests that tolerate the violations: Pillai's
trace plus a permutation p-value for MANOVA, Hotelling T2 with separate
covariances, regularized QDA, HC3 standard errors in PCR, a permutation test in
CCA. Where possible, repeat the method on the 4 PC scores as a check.

## 3. Should the leagues be grouped?

Tests used:

- Hotelling T2 with separate covariances for each pair of adjacent leagues.
- Collapsibility test (multinomial logit, Hosmer, Lemeshow and Sturdivant 2013,
  ch. 8): a logistic regression of league j+1 vs j on the 15 variables; the
  likelihood ratio test of all slopes = 0 asks whether the two leagues can be
  merged. Section number not checked.
- Nested MANOVA: Wilks Lambda = det(E8) / det(E4) tests whether the merged
  leagues have equal mean vectors (df = 15 x 4 = 60).
- Wilks Lambda of every merge of the ordered leagues into contiguous groups.

### Adjacent leagues

| Pair | n | Mahalanobis D | T2 p | Logit LR chi2 | LR p | McFadden R2 | CV AUC |
|---|---|---|---|---|---|---|---|
| 1-2 | 167 / 347 | 0.93 | 2e-12 | 85 | 1e-11 | 0.131 | 0.691 |
| 2-3 | 347 / 553 | 0.76 | 1e-19 | 117 | 9e-18 | 0.097 | 0.682 |
| 3-4 | 553 / 811 | 0.71 | 5e-27 | 155 | 2e-25 | 0.084 | 0.671 |
| 4-5 | 811 / 805 | 0.91 | 4e-62 | 304 | 8e-56 | 0.136 | 0.732 |
| 5-6 | 805 / 621 | 0.90 | 2e-47 | 243 | 3e-43 | 0.124 | 0.714 |
| 6-7 | 621 / 35 | 1.55 | 7e-26 | 74 | 1e-09 | 0.269 | 0.809 |
| 7-8 | 35 / 55 | 2.30 | 5e-15 | 60 | 3e-07 | 0.497 | 0.834 |

Every pair differs (p at most 3e-7), but leagues 1-6 overlap a lot: D 0.71-0.93,
AUC 0.67-0.73. D for the small leagues 7 and 8 is biased upward; with the bias
p(1/n1 + 1/n2) removed from D2 it is about 1.38 (6-7) and 2.15 (7-8).

### Joint test of the four groups {1,2} {3,4} {5,6} {7,8}

- Wilks Lambda 0.833, chi2 = 618.9, df 60, p = 8.5e-94: the merged leagues differ.
- Pillai's trace: 0.714 with 8 groups, 0.609 with 4.
- The 4 groups keep 77.5% of the between-group separation (sum of the
  eigenvalues of E^-1 H).
- LDA on 8 leagues: LD1 carries 92.4%, LD2 5.1%. The leagues lie on one axis.

### Best contiguous merge for each number of groups

| Groups | Best merge | Wilks | 1 - Wilks | Smallest group | Merges tried |
|---|---|---|---|---|---|
| 2 | 1234, 5678 | 0.585 | 0.415 | 1,516 | 7 |
| 3 | 123, 45, 678 | 0.494 | 0.506 | 711 | 21 |
| 4 | 12, 34, 56, 78 | 0.428 | 0.572 | 90 | 35 |
| 5 | 12, 34, 5, 67, 8 | 0.393 | 0.607 | 55 | 35 |
| 6 | 12, 3, 4, 5, 67, 8 | 0.375 | 0.625 | 55 | 21 |
| 7 | 1, 2, 3, 4, 5, 67, 8 | 0.365 | 0.635 | 55 | 7 |
| 8 | no merge | 0.356 | 0.644 | 35 | 1 |

Our four groups are the best of the 35 four-group merges. The runner-up, 12, 34,
567, 8 (Wilks 0.429), keeps Pro separate: 7-8 is the least similar adjacent pair.

The merge tests and Wilks compare groupings but cannot choose the number of
groups: the tests reject every merge at this n, and Wilks always improves with
more groups. Sections 4-6 add variable selection, model comparison and the
choice of groups by BIC and AIC.

## 4. Which variables carry league information

Filter, wrapper and embedded methods on the 15 variables and the 8 leagues.

| Variable | eta2 (8 leagues) | Partial Wilks Lambda | Backward elimination | L1 logit, nonzero of 8 (C/10) | RF permutation importance |
|---|---|---|---|---|---|
| ActionLatency | 0.487 | 0.970 | kept | 8 | 0.034 |
| APM | 0.482 | 0.963 | kept | 4 | 0.015 |
| NumberOfPACs | 0.381 | 0.976 | kept | 4 | 0.020 |
| SelectByHotkeys | 0.365 | 0.976 | kept | 4 | -0.003 |
| GapBetweenPACs | 0.331 | 0.987 | kept | 8 | 0.018 |
| AssignToHotkeys | 0.297 | 0.976 | kept | 6 | -0.006 |
| MinimapAttacks | 0.147 | 0.944 | kept | 8 | 0.005 |
| WorkersMade | 0.142 | 0.980 | kept | 4 | -0.003 |
| UniqueHotkeys | 0.135 | 0.990 | removed 5th | 3 | -0.009 |
| ActionsInPAC | 0.044 | 0.965 | kept | 0 | 0.002 |
| ComplexAbilitiesUsed | 0.042 | 0.992 | kept | 3 | -0.003 |
| MinimapRightClicks | 0.065 | 0.998 | removed 2nd (p = 0.4) | 0 | -0.012 |
| TotalMapExplored | 0.055 | 0.995 | removed 4th | 0 | -0.009 |
| ComplexUnitsMade | 0.038 | 0.998 | removed 1st (p = 0.5) | 2 | -0.001 |
| UniqueUnitsMade | 0.024 | 0.997 | removed 3rd (p = 0.2) | 0 | -0.005 |

- Partial Wilks Lambda: Lambda with all 15 divided by Lambda without the
  variable; 1 means the variable adds nothing. Backward elimination stops at
  partial Lambda <= 0.99, a threshold fixed before the run.
- Other filter results: APM has VIF 31.3 and R2 = 0.968 on the other 14
  (largest weights NumberOfPACs, ActionsInPAC, SelectByHotkeys).
- ActionsInPAC has a small eta2 but a large partial contribution: it carries
  the part of APM that the other variables do not.
- Backward selection by LDA CV accuracy is unstable: accuracy is flat (39.5% with
  15 variables, 39.8% with 3), so it is not used.

These methods flag four variables: MinimapRightClicks, TotalMapExplored,
ComplexUnitsMade and UniqueUnitsMade. All of them treat the 8 leagues as
unordered classes. Section 5 tests the candidates with models for the ordered
league before anything is removed.

## 5. Keep or drop: model comparison

### Columns that can be computed from others

| Column or variable | Computable? | Check |
|---|---|---|
| league groups | yes, exactly: `LeagueIndex` with 7 and 8 merged | not stored; `preprocessing.league_group` |
| zero flags and positive parts | yes, exactly, from the raw values | not stored; `preprocessing.split_zero_inflated` |
| APM | approximately: actions per minute = PACs per minute x actions per PAC | NumberOfPACs x 5,310 x ActionsInPAC: r = 0.876, APM is 1.14 times it (IQR 1.07-1.26); R2 = 0.968 from the other 14 z-scores |
| GapBetweenPACs | no: not 1 / NumberOfPACs, PAC duration is missing | r = 0.515 |
| UniqueHotkeys, TotalMapExplored, UniqueUnitsMade | no: whole-game counts that depend on game length, not in the file | data/raw/README.md |

No behaviour variable is an exact function of the others, so none is dropped
for being derived.

### Tests

- Likelihood ratio (LR) test of nested ordinal logit models of `LeagueIndex`
  (the main model: league is ordered), with AIC and BIC; the same for the
  multinomial logit.
- Rao's F test that the extra variables add no between-league separation.
- Nadeau-Bengio corrected t-test on 10 x 10 repeated stratified CV accuracy of
  LDA (the two models use the same folds).

| Variables | LR vs all 15 (ordinal) | Ordinal AIC | Ordinal BIC | Multinomial BIC | LDA accuracy, 10 x 10 CV |
|---|---|---|---|---|---|
| all 15 | - | 9125.9 | 9260.7 | 9771.8 | 39.46% |
| 13: without MinimapRightClicks, ComplexUnitsMade | chi2 0.4, df 2, p = 0.82 | 9122.3 | 9244.9 | - | 39.76% |
| 12: also without UniqueUnitsMade | chi2 5.1, df 3, p = 0.16 | 9125.0 | 9241.4 | - | 39.61% |
| 11: also without TotalMapExplored | chi2 25.8, df 4, p = 3.5e-5 | 9143.7 | 9254.0 | 9591.1 | 39.71% |
| 10: 11 without APM | chi2 24.6 vs the 11, df 1, p = 7e-7 | 9166.3 | 9270.5 | 9555.2 | 40.10% |
| 14: 15 without APM | chi2 18.8, df 1, p = 1.4e-5 | 9142.7 | 9271.4 | 9731.5 | 39.86% |

- Dropping one variable from the 15 (ordinal LR, df 1): MinimapRightClicks
  p = 0.72, ComplexUnitsMade p = 0.60, UniqueUnitsMade p = 0.049,
  TotalMapExplored p = 0.002.
- 11 vs 15: multinomial LR chi2 47.0, df 28, p = 0.014; Rao partial Lambda
  0.985, F(28, 12159) = 1.81, p = 0.005.
- No LDA accuracy difference is significant (corrected t, p = 0.25-0.81).
- Zero-inflated coding: adding the 3 zero flags to the 15 z-scores gives LR
  chi2 3.8, df 3, p = 0.28, AIC 9125.9 to 9128.1, BIC 9260.7 to 9281.3. The
  flags plus positive parts instead of the 3 z-scores: AIC 9133.9, BIC 9287.1,
  LDA accuracy -0.11 points (p = 0.81).

Decision: `config.LEAGUE_VARS` = 13 variables, without MinimapRightClicks and
ComplexUnitsMade. It is the only set that loses nothing against the 15
(p = 0.82) and improves both AIC and BIC. The first choice of 11 variables lost
information: TotalMapExplored carries ordered league information that the
unordered methods of section 4 missed. APM stays: dropping it loses
information in every test. The zero flags and positive parts are not kept. The
two dropped variables stay in `BEHAVIOUR_VARS` for PCA, factor analysis,
clustering and CCA. MANOVA and T2 keep all 15, so the variables are not chosen
and tested on the same question.

## 6. Choosing the grouping

Rule fixed before the run: neighbouring leagues only; every group at least 75
rows (5 x 15 variables); normal model with one mean per group and a common
covariance; number of groups and cut points chosen by BIC and by AIC; the BIC
choice must win at least 50% of 200 bootstrap resamples, otherwise the simpler
of the top groupings is taken. 64 of the 128
groupings meet the size rule. Leagues 7 (35) and 8 (55) are below 75 alone,
so every allowed grouping merges them.

| Variables | BIC choice | AIC choice | BIC bootstrap wins |
|---|---|---|---|
| all 15 | 12, 3, 4, 5, 6, 78 | 1, 2, 3, 4, 5, 6, 78 | 121 / 200 |
| **13 `LEAGUE_VARS`** | 12, 3, 4, 5, 6, 78 | 1, 2, 3, 4, 5, 6, 78 | **98 / 200** (seven groups: 84) |
| 11 (first choice) | 1, 2, 3, 4, 5, 6, 78 | 1, 2, 3, 4, 5, 6, 78 | 144 / 200 |
| 10 (11 without APM) | 1, 2, 3, 4, 5, 6, 78 | 1, 2, 3, 4, 5, 6, 78 | 168 / 200 |

On 13 variables BIC's choice (Bronze and Silver merged) wins only 98 of 200
resamples, below the 50% rule; the runner-up is the seven groups (84), which
AIC picks. On 15 variables the former four groups rank 9th of 64 by BIC (+170)
and 17th by AIC. Whether Bronze and Silver merge depends on the variable set,
so that merge is not supported.

Checks on 15 variables:

| Grouping | Nested MANOVA vs 8 leagues | Separation kept | Pillai |
|---|---|---|---|
| 1, 2, 3, 4, 5, 6, 78 | Lambda 0.968, p = 9e-17 | 97.3% | 0.686 |
| 12, 3, 4, 5, 6, 78 | Lambda 0.941, p = 3e-28 | 93.9% | 0.669 |
| 12, 34, 56, 78 | Lambda 0.833, p = 8.5e-94 | 77.5% | 0.609 |

LDA on 8 leagues (10-fold CV) classifies 83% of GrandMaster games as Master and
6% correctly; league 7 has a small prior (35 rows).

### Decision

Seven groups: Bronze 167, Silver 347, Gold 553, Platinum 811, Diamond 805,
Master 621, GM-Pro 90 (`config.LEAGUE_GROUP_BINS` = [0, 1, 2, 3, 4, 5, 6, 8]).
The only merge is forced by the size rule; no other merge is stable. The groups
are computed by `preprocessing.league_group(LeagueIndex)` and not stored in the
data files. Sections 1 and 2 above were run with the former four groups.

With the seven groups: LDA on the 13 `LEAGUE_VARS` reaches 39.9% CV accuracy
(balanced 39.7%, baseline 23.9%, within one group 86.1%); QDA 37.6%, QDA with
reg_param 0.1 39.4%; MANOVA on 15 variables gives
Wilks 0.368 and Pillai 0.686; all 21 pairs differ after Bonferroni (largest
p = 2e-12); k-means k = 2 has ARI 0.106 against the groups.

Limitation: variables and grouping were chosen on all 3,394 rows with no
held-out set.

## Reference

Hosmer, D. W., Lemeshow, S. and Sturdivant, R. X. (2013). Applied Logistic
Regression, 3rd ed. Wiley. doi:10.1002/9781118548387

Nadeau, C. and Bengio, Y. (2003). Inference for the generalization error.
Machine Learning 52(3): 239-281. doi:10.1023/A:1024068626366
