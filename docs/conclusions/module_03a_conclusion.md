# Module 03a conclusion: Distributional assumptions

Owner: see `docs/modules/module_03a.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Decide whether $T^2$ and MANOVA assumptions hold and which statistic to trust.

## Definitions
One sentence for each technical term used below.
- Shapiro-Wilk test: tests whether one variable is normal; H0: normal.
- Q-Q plot: observed quantiles against normal quantiles; a straight line means normal.
- Mardia test: tests multivariate skewness and kurtosis.
- Squared Mahalanobis distance: distance of a point from the centre that accounts for correlations; roughly chi-square with p degrees of freedom under normality.
- Box's M test: tests whether covariance matrices are equal in all groups.
- Levene test: tests equal variances of one variable across groups.

## Results
One block per figure or table. Every number comes from your notebook.

### Univariate normality table, raw and transformed
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Mardia and Henze-Zirkler tests
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Mahalanobis Q-Q plot (`figures/mvn_qq.png`)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Box's M and Levene per variable
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- With n = 897 the tests reject for small deviations, so judge size with plots and effect sizes.
- Box's M is itself sensitive to non-normality.
- Residual-based checks are approximate because fitting creates dependence.

## References
- Mardia, K. V. (1970). Measures of multivariate skewness and kurtosis with applications. Biometrika 57(3), 519-530.
- Box, G. E. P. (1949). A general distribution theory for a class of likelihood criteria. Biometrika 36, 317-346.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
