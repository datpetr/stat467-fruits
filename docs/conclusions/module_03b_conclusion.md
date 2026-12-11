# Module 03b conclusion: Mean vectors and MANOVA

Owner: see `docs/modules/module_03b.md`. Status: not started. Suggested structure; keep what is useful.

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
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Simultaneous and Bonferroni intervals for `MINOR_AXIS`, `MeanRR`, `MeanRG`
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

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
