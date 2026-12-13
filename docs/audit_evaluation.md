# Audit evaluation: every issue, tested step by step

Checks the issues in "STAT467: Issues and corrections" (audit of commit `ac400a7`) against our data. Run on 2026-12-11.
The deadline item is closed: December 25, confirmed by email.

Data: 897 cleaned fruit, 7 cultivars, 13 predictors (P13), seed 467 unless stated. "Transformed" means Yeo-Johnson then standardized (`clean_z.csv`).

These numbers come from one-off check scripts, not from the module notebooks. Reproduce a number in its notebook before putting it on a slide.

## Status of the fixes (2026-12-11)

The step sections below describe the state *before* the fixes.

| Step | Status | Still to do |
|---|---|---|
| 1, 2 | Fixed: code, notebook, conclusion, guides (D11) | - |
| 3 | Fixed and tested: cleaned files carry `raw_row` (D12) | - |
| 4 | Plan corrected (D13) | Sam runs 03a per cultivar |
| 5, 6 | Plan corrected (D13) | Petr writes 03b |
| 7 | `compare_transforms()` fixed; briefs 05a and 05b corrected | Liza and Sam write 05a, 05b |
| 8 | Plan corrected | Liza writes 04a |
| 9 | Plans and limitations corrected | Sam (04b), Petr (06), unassigned (07) |
| 10 | Fixed and tested from a fresh unpack (D14) | Add the slides, then run the script |

The PDF copies of the protocol, setup guide and work guides were not regenerated; the Markdown files are the current ones.

## Summary

| Step | Issue | Confirmed? | Changes a main conclusion? | Module (owner) |
|---|---|---|---|---|
| 1 | `SHAPEFACTOR_4` is calculated from the target | Yes | No | 01 (Petr) |
| 2 | "Leakage" used for mere correlation | Yes | No | 01 (Petr) |
| 3 | `drop_flagged()` matches rows by position | Yes | Would corrupt robustness reruns | 01 (Petr) |
| 4 | Normality checked on pooled data | Yes | Yes: "no heavy tails left" is false | 03a (Sam) |
| 5 | One-sample $T^2$ uses an estimated reference | Yes | Yes: the test is invalid | 03b (Petr) |
| 6 | Unequal covariances; permutation, MANOVA, follow-ups | Yes | No, cultivars still differ | 03b (Petr) |
| 7 | Transform fitted before cross-validation | Yes | No (0.02 points) | 05a (Liza), 05b (Sam) |
| 8 | PCR with 13 components is just OLS | Yes | Yes: PCA adds nothing to prediction | 04a (Liza) |
| 9 | Factor analysis, clustering, CCA | Mostly | Wording and interpretation | 04b (Sam), 06 (Petr), 07 |
| 10 | Submission package incomplete | Yes | Upload may not run | infra |

---

## Step 1: `SHAPEFACTOR_4` is calculated from the target

**Claim:** `SHAPEFACTOR_4 = 4·AREA / (π·MAJOR_AXIS·MINOR_AXIS)`, and `MAJOR_AXIS` is what PCR predicts.

| Test | Result |
|---|---|
| Formula vs recorded column | largest difference 0.00005 (rounding) |
| Regress recorded on formula | slope 0.99999 ± 0.00009, intercept 0.000001 ± 0.00009, R² 0.999998 |
| Pearson correlation with `MAJOR_AXIS` | -0.034, p = 0.31 |
| Spearman correlation with `MAJOR_AXIS` | -0.411, p < 0.001 |
| Recover length from area, width and this variable | within 0.05 pixels |
| CV error (RMSE, px) of 13 predictors, without vs with it | 64.47 vs 63.34 |

**Conclusion:** it is derived from the target. Low linear correlation did not show that.

**Fix:** correct D06 and the reason in `config.DROPPED`; add the formula to `shape_formula_check()`. It was never in P13, so no result changes.

---

## Step 2: what counts as leakage

**Leakage** means a predictor is calculated from the target, or is not available at prediction time. High correlation alone is not leakage.

**Test:** rebuild each dropped variable from its formula and see whether the formula needs `MAJOR_AXIS`.

| Variable | Formula matches (r) | Uses `MAJOR_AXIS`? | r with `MAJOR_AXIS` |
|---|---|---|---|
| `SHAPEFACTOR_1` | 0.999 | yes | -0.82 |
| `ASPECT_RATIO` | 1.000 | yes | 0.18 |
| `ECCENTRICITY` | 1.000 | yes | 0.05 |
| `COMPACTNESS` | 1.000 | yes | -0.13 |
| `SHAPEFACTOR_3` | 1.000 | yes | -0.11 |
| `SHAPEFACTOR_4` | 1.000 | yes | -0.03 |
| `SHAPEFACTOR_2` | 0.998 | no | -0.96 |
| `EQDIASQ` | 1.000 | no | 0.92 |
| `ROUNDNESS` | 1.000 | no | -0.34 |
| `PERIMETER` | not tested | no (measured) | 0.97 |
| `CONVEX_AREA` | not tested | no (measured) | 0.91 |

**Conclusion:** six variables are real leakage. `PERIMETER`, `CONVEX_AREA`, `EQDIASQ` and `SHAPEFACTOR_2` are legitimate predictors that we choose to leave out.

The `ALLdaub4` variables are each half of the matching `Mean` (ratio 0.4998 to 0.5001): rescaled copies, so dropping them is right.

**Fix:** wording only, in `config.DROPPED` and `docs/setup_guide.md`:
"We predict length from width and colour. Variables calculated from length are excluded as leakage; other size measurements are excluded by choice."

---

## Step 3: `drop_flagged()` can remove the wrong fruit

**Problem:** it finds the 11 outliers by row position, which only works if the file is in its original order.

**Test:** apply the function to the same data in different orders.

| Input | Rows removed | Correct ones |
|---|---|---|
| Original order | 11 | 11 |
| Sorted by `MINOR_AXIS` | 11 | **0** |
| Shuffled | 11 | **1** |
| Without BERHI | crashes (`IndexError`) | - |

**Conclusion:** it fails silently, which is the dangerous case.

**Fix:** save a `raw_row` column in `clean_raw.csv` and `clean_z.csv`, then match by ID:

```python
def drop_flagged(df):
    flagged = pd.read_csv(config.FLAGGED_OUTLIERS)["raw_row"]
    return df[~df["raw_row"].isin(flagged)]
```

This replaces decision D09 (no ID column), so log a new decision. Add a test that shuffles the data first.

---

## Step 4: normality must be checked inside each cultivar

**Problem:** MANOVA and LDA assume normality *within* each group. Mixing seven groups can hide problems.

**Test:** skewness (asymmetry) and excess kurtosis (heavy tails) of the transformed variables, per cultivar. Our limits: |skew| ≤ 1, kurtosis ≤ 3. Mardia tests normality of all 13 variables together.

| Group | n | Max abs skew | Max kurtosis | Shapiro rejections (of 13, Bonferroni) | Mardia skewness p |
|---|---|---|---|---|---|
| **Pooled** | 897 | **0.30** | **-0.14** | - | - |
| BERHI | 65 | **1.06** | 2.02 | 2 | < 0.001 |
| DEGLET | 98 | 0.75 | 2.06 | 0 | < 0.001 |
| DOKOL | 204 | 0.65 | 1.45 | 5 | < 0.001 |
| IRAQI | 72 | **1.25** | 2.18 | 3 | < 0.001 |
| ROTANA | 166 | 0.78 | 1.09 | 1 | < 0.001 |
| SAFAVI | 198 | **1.73** | **7.12** | 8 | < 0.001 |
| SOGAY | 94 | 0.77 | 0.60 | 1 | < 0.001 |

**Conclusion:** pooled data look fine, but three cultivars break the skew limit and SAFAVI has heavy tails (`KurtosisRG`). Every cultivar fails multivariate normality.

**Fix:** in 03a, run these checks per cultivar with Q-Q plots, raw and transformed. Remove the claim that heavy tails are gone. Confirm mean tests with a bootstrap. Report means in original units.

**Oral exam:** "Pooled data looked normal, but within SAFAVI there are still heavy tails, so we confirm our tests with the bootstrap."

---

## Step 5: the one-sample Hotelling $T^2$ is invalid

**Problem:** the plan splits the data in two and tests half A against the mean of half B, as if that mean were a known constant. It is itself uncertain.

**Test:** repeat the random split 5,000 times. Both halves come from the same data, so a correct 5% test should reject about 5% of the time.

| Method | False rejection rate | Should be |
|---|---|---|
| One-sample $T^2$ against the other half's mean | **27.0%** | 5% |
| Two-sample $T^2$ between the halves | 4.8% | 5% |

Theory predicts 27.2% for the first.

**Conclusion:** the planned test is wrong more than five times too often. The pilot's p = 0.529 was one lucky split.

**Fix:** drop the split-half test. Report confidence intervals for one cultivar's mean vector. For DOKOL (original units, 95% simultaneous):

| Variable | Mean | Hotelling $T^2$ interval | Bonferroni interval | Bootstrap interval |
|---|---|---|---|---|
| `MINOR_AXIS` (px) | 342.95 | 336.72 to 349.18 | 337.64 to 348.26 | 337.72 to 348.45 |
| `MeanRR` | 123.63 | 120.03 to 127.24 | 120.57 to 126.70 | 120.30 to 126.60 |
| `MeanRG` | 120.52 | 116.44 to 124.59 | 117.04 to 123.99 | 116.82 to 123.89 |

Bonferroni and bootstrap agree closely.

---

## Step 6: unequal covariances, MANOVA and follow-up tests

**Covariance** describes how spread out a group is and how its variables move together. Classical $T^2$ and MANOVA assume it is the same in every group.

### 6a. Is it the same?

| Test | Raw | Transformed |
|---|---|---|
| Box's M (df 546) | 7,065.6, p < 0.001 | 4,739.0, p < 0.001 |
| Levene rejections (of 13) | 13 | 12 (pilot said 11) |

Largest/smallest SD between cultivars: `MeanRR` 2.80, `MeanRG` 2.70. **No, they differ a lot.**

### 6b. Does label permutation still work?

**Test:** simulate two groups with *equal means* but the real covariances of BERHI and DOKOL, then run the permutation test (400 simulations, 199 permutations each).

| Group sizes (BERHI-like, DOKOL-like) | False rejection rate |
|---|---|
| 65, 204 | 7% |
| 204, 65 | **34.5%** |

**Conclusion:** permutation is not a safe fix when spreads differ, especially when the more spread-out group is the smaller one.

### 6c. Two cultivars: DOKOL vs SAFAVI

| Statistic | Value |
|---|---|
| Pooled $T^2$ (assumes equal covariance) | 7,755.5 |
| Separate-covariance Wald statistic | 7,792.7 |
| Largest of 2,000 bootstrap values when means are equal | 44.8 |
| Bootstrap p | ≤ 0.0005 |

### 6d. All seven cultivars

| Statistic | Value |
|---|---|
| Wilks' lambda / Pillai's trace (classical) | 0.00163 / 2.959 |
| Separate-covariance Wald, transformed | 31,095.7 (bootstrap 95% cutoff 124.0, p ≤ 0.0005) |
| Separate-covariance Wald, raw | 25,596.5 (bootstrap 95% cutoff 133.1, p ≤ 0.0005) |

The bootstrap first shifts every group to the same mean, keeps each group's own spread, then resamples.

### 6e. Which variables and which pairs differ?

Welch ANOVA (does not assume equal variances) with Holm correction: all 13 variables differ, all adjusted p < 0.001.

| Variable | η² (share of variation explained by cultivar) |
|---|---|
| `MINOR_AXIS` | 0.888 |
| `MeanRR` | 0.772 |
| `KurtosisRG` | 0.757 |
| `StdDevRG` (lowest) | 0.406 |

All 21 cultivar pairs differ (separate-covariance $T^2$, Holm, all adjusted p < 0.001). The closest pair is DEGLET and SOGAY.

**Conclusion:** the original conclusion survives; only the justification changes.

**Fix in 03b:** show classical MANOVA as the course method; back it with the separate-covariance bootstrap; replace ANOVA + Kruskal-Wallis with Welch + Holm; write tiny p-values as "p < 0.001", never 0.

**Also state as a limitation:** the data have no tree or batch ID, so we assume fruit are independent and cannot check it.

**Oral exam:** "Covariances differ, so we used a test that doesn't assume they're equal, and the cultivars still clearly differ."

---

## Step 7: the transform leaks into cross-validation

**Problem:** Yeo-Johnson was fitted on all 897 fruit before splitting, so test fruit influenced training.

**Test:** 5-fold cross-validation repeated 10 times, same folds, both ways.

| Model | Fitted on all rows | Fitted inside each fold | Difference |
|---|---|---|---|
| LDA | 92.11% | 92.09% | 0.02 points |
| QDA | 92.33% | 92.31% | 0.02 points |

LDA vs QDA (corrected resampled t-test): difference -0.22 points, 95% CI -1.82 to 1.37, p = 0.78. Always guessing the largest class gives 22.7%.

**Conclusion:** the effect is negligible but the procedure is wrong. LDA and QDA perform the same; neither is "better".

**Fix in 05a and 05b:** start from `clean_raw.csv` and put the transform inside the pipeline:

```python
make_pipeline(PowerTransformer(), LinearDiscriminantAnalysis())
```

---

## Step 8: PCR vs ordinary regression

**PCR** replaces the predictors with a few principal components, then runs regression. **RMSE** is the typical prediction error in pixels.

**Test:** 5-fold CV, everything fitted inside each fold.

| Model | RMSE (px) |
|---|---|
| Predict the average for every fruit | 143.19 |
| Width (`MINOR_AXIS`) only | 94.95 |
| PCR, 3 components (86.8% of predictor variance) | 95.03 |
| PCR, 5 components | 71.04 |
| Ordinary regression, raw predictors | 67.27 |
| PCR, 10 components | 67.03 |
| **PCR, all 13 components** | **64.62** |
| **Ordinary regression, transformed predictors** | **64.62** |

The last two give identical predictions (largest difference 0.000000000003 px). Choosing the number of components inside each training fold picked 13 every time (RMSE 64.62).

**Conclusion:** the gain over raw regression (67.27 to 64.62) comes from the transformation, not from PCA. PCR gives no dimension reduction here. Three components explain most of the predictor variance but predict no better than width alone.

**Fix in 04a:** compare PCR with regression on the *same* transformed data and say plainly that all 13 components are needed.

**Oral exam:** "Components that explain the most variance aren't necessarily the ones that predict length."

---

## Step 9: factor analysis, clustering, CCA

### 9a. Factor analysis (04b)

**Problem:** the PCA component count shouldn't decide the number of factors.

| Criterion | Suggested number |
|---|---|
| Parallel analysis for PCA | 2 |
| Parallel analysis for factors | 7 or more (not useful here) |

| Factors | RMSR, ML / minres (leftover correlation, lower is better) | Smallest uniqueness, ML / minres |
|---|---|---|
| 2 | 0.073 / 0.059 | 0.018 / 0.058 |
| 3 | 0.037 / 0.030 | 0.009 / 0.025 |
| 4 | 0.031 / 0.021 | 0.005 / 0.027 |
| 5 | 0.030 / 0.013 | 0.005 / **-0.003** |

**Conclusion:** the criteria disagree, so choose on residuals and interpretability. Three factors is defensible (RMSR below 0.05, 80% of variance with ML). The 4-factor solution has a very small but positive uniqueness: call it "near the boundary", not a Heywood case.

**Fix:** report ML and minres side by side; don't lean on the ML fit test, which assumes normality.

### 9b. Clustering (06)

**Problem:** 12 of 13 variables (92%) describe colour.

**Test:** ARI measures agreement between two groupings (1 = identical, 0 = chance).

| Compared with the 2 clusters from all 13 variables | ARI |
|---|---|
| Clusters from colour only | 0.96 |
| Clusters from width only | 0.05 |
| Clusters without the Yeo-Johnson step | 0.79 |
| True cultivars | 0.26 |

**Conclusion:** these are colour clusters; size barely matters.

**Fix:** say so. Also disclose that preprocessing was chosen by looking at cultivar labels (k-means ARI, LDA accuracy), so the pipeline isn't fully unsupervised.

### 9c. CCA (07, bonus)

**Problem:** the planned Wilks tests assume normality.

| Pair | Canonical correlation | Bootstrap 95% CI | Wilks p (assumes normality) |
|---|---|---|---|
| 1 | 0.955 | 0.950 to 0.961 | < 0.001 |
| 2 | 0.822 | 0.802 to 0.844 | < 0.001 |
| 3 | 0.640 | 0.601 to 0.684 | < 0.001 |
| 4 | 0.414 | 0.370 to 0.471 | < 0.001 |
| 5 | 0.318 | 0.259 to 0.373 | < 0.001 |
| 6 | 0.032 | 0.002 to 0.098 | 0.34 |

Permutation test of pair 1 (no normality needed): largest of 2,000 shuffled values 0.21 against 0.955, p ≤ 0.0005.

**Conclusion:** pair 1 is solid. The permutation test covers pair 1 only, so call the Wilks p-values for pairs 2 to 5 approximate.

---

## Step 10: submission package

**Test:** ran `scripts/build_submission.sh` on a clean copy of the repository.

| Check | Result |
|---|---|
| Slides missing | prints a message but still reports success |
| `data/raw/dates.csv` included | no |
| `uv.lock` (exact package versions) included | no |
| `clean_z.csv`, `flagged_outliers.csv`, `cleaning_log.csv` included | no |
| `tests/` included | no |
| Talk length in `presentation/outline.md` | 15.5 minutes including buffer; limit is 15 |

**Conclusion:** the uploaded code would not run for the instructor.

**Fix:** add `data/` and `uv.lock` to the zip, exit with an error if the slides are missing, unzip into an empty folder and run it once, and cut at least 0.5 minutes from the talk.

---

## Order of work

1. **Petr:** steps 1 to 3 (small, and others depend on the cleaned files).
2. **Sam:** step 4, since 03b depends on it.
3. **Petr:** steps 5 and 6.
4. **Liza and Sam:** steps 7 and 8.
5. **Sam and Petr:** step 9.
6. **Before upload:** step 10.
