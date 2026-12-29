# Module 03b conclusion: Mean vectors and MANOVA

Owner: Petr. Status: done, awaiting review (notebook `notebooks/module_03b_mean_vectors_manova.ipynb`, run 2026-12-13; evidence from 03a added 2026-12-14).

## Objective
Test whether the cultivars differ in their mean vector and by how much.

## Definitions
One sentence for each technical term used below.
- Hotelling's $T^2$: the multivariate version of the t-test for a mean vector.
- Simultaneous confidence interval: an interval for each variable that holds for all of them together.
- Wilks lambda, Pillai trace, Hotelling-Lawley, Roy root: four MANOVA statistics; Pillai is the least sensitive to unequal covariances.
- Bootstrap: resampling the data with replacement to see how much a statistic varies by chance.
- Separate-covariance test: compares means while letting each group have its own spread.
- Eta squared: the share of a variable's variance explained by the cultivar.

## Results
One block per figure or table. Every number comes from your notebook.

### Mean vector of one cultivar (DOKOL): what the data say
**Observation:** The uncertainty about the average fruit is much smaller than the differences between single fruit.

**Statistical evidence:** n = 204; mean width 343 ± 5 px, channel RR 124 ± 3, channel RG 121 ± 3 (Bonferroni 95%); SD between fruit 31 px, 18, 21.

**Conclusion:** The average DOKOL fruit is about 343 px wide with channel means of about 124 (RR) and 121 (RG). This describes the average, not a single fruit.

### Simultaneous and Bonferroni intervals for `MINOR_AXIS`, `MeanRR`, `MeanRG`
**Observation:** $T^2$, Bonferroni and bootstrap intervals almost coincide; $T^2$ is the widest. With 3 intervals we report Bonferroni (D36). Figure: `figures/module_03b_mean_region.png`.

**Statistical evidence:** $T^2$: width 336.7 to 349.2 px, channel RR 120.0 to 127.2, channel RG 116.4 to 124.6. Bonferroni: 337.6 to 348.3, 120.6 to 126.7, 117.0 to 124.0. Bootstrap limits within 0.3 of Bonferroni.

**Conclusion:** The intervals can be trusted although normality is doubtful. Robustness: without the 5 flagged DOKOL fruit the means change by less than 1 unit; conclusion unchanged.

### Two cultivars: DOKOL against SAFAVI, separate-covariance $T^2$ with bootstrap
**Observation:** Safavi fruit are wider than Dokol fruit and have much lower means in channels RR and RG.

**Statistical evidence:** n = 204 and 198; $T^2 = 7793$ against a bootstrap 95% cutoff of 24, p < 0.001 (pooled $T^2 = 7755$); Mahalanobis D = 8.8; mean width 343 against 491 px, mean of channel RR 124 against 51.

**Conclusion:** The two cultivars have different mean vectors, and the difference is large.

### Which variables differ between Dokol and Safavi (13 simultaneous intervals)
**Observation:** no interval reaches 0 (`figures/module_03b_dokol_safavi.png`).

**Statistical evidence:** 13 of 13 $T^2$ simultaneous intervals (bootstrap cutoff 24) exclude 0; largest: mean RG 2.23 standard deviations (1.96 to 2.51); smallest: standard deviation RG 1.08 (0.71 to 1.45).

**Conclusion:** the two cultivars differ in size, colour level and colour distribution.

### MANOVA across the 7 cultivars, four statistics
**Observation:** All four statistics reject equal mean vectors.

**Statistical evidence:** Wilks lambda 0.0016, Pillai trace 2.96, Hotelling-Lawley 21.97, Roy 10.59; all p < 0.001 (approximate, because spreads differ).

**Conclusion:** At least one cultivar has a different mean vector.

### Separate-covariance Wald statistic for 7 cultivars, with bootstrap
**Observation:** The observed statistic is far above what chance produces.

**Statistical evidence:** Wald 31,096 against a bootstrap 95% cutoff of 124, p < 0.001 (2000 resamples).

**Conclusion:** The result holds without assuming equal spread.

### Welch ANOVA with Holm correction and eta squared per variable
**Observation:** Every variable differs between cultivars; width, the mean of channel RR and the kurtosis of channel RG separate them most (`figures/module_03b_eta2.png`).

**Statistical evidence:** all 13 Holm-adjusted p < 0.001; eta2 (transformed scale): MINOR_AXIS 0.89, MeanRR 0.77, KurtosisRG 0.76, lowest StdDevRG 0.41.

**Conclusion:** The cultivar explains most of the variation in width and much of it in colour.

### Pairs of cultivars (separate-covariance $T^2$, Holm over 21 pairs)
**Observation:** Every pair differs, but some are much closer than others.

**Statistical evidence:** 21 of 21 pairs differ (adjusted p = 0.011, the smallest possible with 2000 resamples). Closest: Deglet and Sogay (D = 2.3), Deglet and Dokol (3.1). Farthest: Dokol and Iraqi (11.3), Rotana and Safavi (11.0).

**Conclusion:** All seven cultivars have different mean vectors; Deglet and Sogay are the most alike.

## Module conclusion
The seven cultivars have different mean vectors of width and colour (MANOVA Pillai 2.96; separate-covariance Wald 31,096 against a bootstrap cutoff of 124, p < 0.001). The differences are large: cultivar explains 89% of the variation in transformed width and 77% of that in the mean of channel RR. All 21 pairs differ, with Deglet and Sogay the closest (D = 2.3) and Dokol and Iraqi the farthest (D = 11.3). For example, Safavi fruit average 491 px in width against 343 px for Dokol and have a much lower mean in channel RR (51 against 124).

## Robustness (without outliers, with the abnormal fruit kept): unchanged or changed?
Unchanged. Without the 11 flagged fruit: $T^2$ 7586, Wald 30,705, 21 of 21 pairs. With the abnormal fruit kept: $T^2$ 6359, Wald 28,693, 21 of 21 pairs.

## Assumptions checked and what was done when they failed
Source: notebook step 0 (`figures/module_03b_assumptions.csv`), building on `notebooks/module_03a_assumptions.ipynb`, sections 2 and 3.

| Assumption | Needed for | Result | What we did |
|---|---|---|---|
| Independent fruit | all steps | cannot be tested (no tree or batch identifier) | stated as a limitation |
| Enough fruit | all steps | Dokol 204 fruit for 3 variables; smallest cultivar Berhi 65 for 13 | central limit theorem for the means |
| Central limit theorem works | steps 3 to 5 | resampled means of Berhi (smallest) and Safavi (heaviest tails): largest \|skewness\| 1.056 → 0.093 and 1.727 → 0.149; largest \|excess kurtosis\| 2.019 → 0.472 and 7.121 → 0.282 | means close to normal; p-values still from the bootstrap |
| Normality, Dokol, 3 raw variables | step 1 | Shapiro-Wilk rejects 3 of 3; Henze-Zirkler p < 0.001 | bootstrap interval as a check; it agrees within 0.3 |
| Normality, 13 variables | steps 3 to 5 | Henze-Zirkler rejects in 7 of 7 cultivars (p < 0.001) | p-values from a bootstrap within each cultivar |
| Equal covariance, Dokol and Safavi | step 3 | Box's M corrected $\chi^2 = 2037.63$, 91 df, p < 0.001 | separate-covariance $T^2$ |
| Equal covariance, all 7 | steps 4 and 5 | Box's M $\chi^2 = 4738.99$, 546 df, p < 0.001; Levene rejects 12 of 13 (Holm) | Pillai's trace plus a separate-covariance Wald test; Welch ANOVA |
| Covariance can be inverted | steps 3 to 5 | condition numbers 383 to 911 | no action needed |
| Outliers | all steps | robustness reruns | no decision changes |

The classical tests (pooled $T^2$, MANOVA) and the tests without these assumptions lead to the same decisions.

## Limitations
- Covariance matrices differ between cultivars (Box's M, module 03a), so classical p-values are approximate and are backed by a separate-covariance bootstrap.
- Bootstrap p-values cannot go below 1/2001, so they are written as bounds.
- No tree or batch identifier: independence of fruit is assumed.
- A tiny p-value with n = 897 says little about size; use eta squared and the mean differences in pixels.
- The fruit are not a random sample of all date fruit; the result describes this dataset.

## References
- Hotelling, H. (1931). The generalization of Student's ratio. Annals of Mathematical Statistics 2(3), 360-378.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
