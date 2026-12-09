# Module 03b conclusion: Mean vectors and MANOVA

Owner: see `docs/modules/module_03b.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Test whether the cultivars differ in their mean vector and by how much.

## Definitions
One sentence for each technical term used below.
- Hotelling's T2: the multivariate version of the t-test for a mean vector.
- Simultaneous confidence interval: an interval for each variable that holds for all of them together.
- Wilks lambda, Pillai trace, Hotelling-Lawley, Roy root: four MANOVA statistics; Pillai is the least sensitive to unequal covariances.
- Permutation test: a p-value from reshuffling the group labels.
- Eta squared: the share of a variable's variance explained by the cultivar.

## Results
One block per figure or table. Every number comes from your notebook.

### One-sample T2: random half against the other half, and a shifted-mean check
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Simultaneous and Bonferroni intervals for `MINOR_AXIS`, `MeanRR`, `MeanRG`
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Two-sample T2: DOKOL against SAFAVI with a permutation p-value
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### MANOVA across the 7 cultivars, four statistics
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Permutation test of Pillai's trace
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### ANOVA with Bonferroni and eta squared per variable
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- Covariance matrices differ between cultivars, so Pillai's trace and a bootstrap check are preferred.
- A tiny p-value with n = 897 says little about size; use eta squared and the mean differences in pixels.
- The fruit are not a random sample of all date fruit; the result describes this dataset.

## References
- Hotelling, H. (1931). The generalization of Student's ratio. Annals of Mathematical Statistics 2(3), 360-378.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
