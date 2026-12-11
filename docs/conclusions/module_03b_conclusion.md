# Module 03b conclusion: Mean vectors and MANOVA

Owner: see `docs/modules/module_03b.md`. Status: draft (DOKOL intervals done; two-sample and MANOVA wait for 03a). Suggested structure; keep what is useful.

## Objective
Test whether the cultivars differ in their mean vector and by how much.

## Definitions
One sentence for each technical term used below.
- Hotelling's T2: the multivariate version of the t-test for a mean vector.
- Simultaneous confidence interval: an interval for each variable that holds for all of them together.
- Wilks lambda, Pillai trace, Hotelling-Lawley, Roy root: four MANOVA statistics; Pillai is the least sensitive to unequal covariances.
- Bootstrap: resampling the data with replacement to see how much a statistic varies by chance.
- Separate-covariance test: compares means while letting each group have its own spread.
- Eta squared: the share of a variable's variance explained by the cultivar.

## Results
One block per figure or table. Every number comes from your notebook.

### Mean vector of one cultivar (DOKOL): what the data say
**Observation:** The uncertainty about the average fruit is much smaller than the differences between single fruit.

**Statistical evidence:** n = 204; mean width 343 ± 6 px, red 124 ± 4, green 121 ± 4 (T2 95%); SD between fruit 31 px, 18, 21.

**Conclusion:** The average DOKOL fruit is about 343 px wide with red about 124 and green about 121. This describes the average, not a single fruit.

### Simultaneous and Bonferroni intervals for `MINOR_AXIS`, `MeanRR`, `MeanRG`
**Observation:** T2, Bonferroni and bootstrap intervals almost coincide; T2 is the widest.

**Statistical evidence:** T2: width 336.7 to 349.2 px, red 120.0 to 127.2, green 116.4 to 124.6. Bonferroni: 337.6 to 348.3, 120.6 to 126.7, 117.0 to 124.0. Bootstrap limits within 0.3 of Bonferroni.

**Conclusion:** The intervals can be trusted although normality is doubtful. Robustness: without the 5 flagged DOKOL fruit the means change by less than 1 unit; conclusion unchanged.

### Two cultivars: DOKOL against SAFAVI, separate-covariance T2 with bootstrap
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### MANOVA across the 7 cultivars, four statistics
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Separate-covariance Wald statistic for 7 cultivars, with bootstrap
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Welch ANOVA with Holm correction and eta squared per variable
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- Covariance matrices differ between cultivars, so classical p-values are approximate and are backed by a separate-covariance bootstrap.
- No tree or batch identifier: independence of fruit is assumed.
- A tiny p-value with n = 897 says little about size; use eta squared and the mean differences in pixels.
- The fruit are not a random sample of all date fruit; the result describes this dataset.

## References
- Hotelling, H. (1931). The generalization of Student's ratio. Annals of Mathematical Statistics 2(3), 360-378.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
