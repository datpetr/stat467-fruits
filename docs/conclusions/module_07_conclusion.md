# Module 07 conclusion: Canonical correlation analysis (bonus)

Owner: see `docs/modules/module_07.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Describe how the mean and spread of the colour channels relate to their skewness and kurtosis.

## Definitions
One sentence for each technical term used below.
- Canonical correlation: the correlation between the best linear combinations of two sets of variables.
- Canonical variate: one such combination.
- Canonical loading: the correlation of an original variable with its canonical variate.
- Sequential Wilks test: tests the canonical correlations one after another; H0: this and all later correlations are zero.

## Results
One block per figure or table. Every number comes from your notebook.

### Canonical correlations
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Sequential Wilks tests
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Canonical loadings
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Held-out or permutation check
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- Both sets come from the same pixels, so a high first correlation is expected and is not independent evidence.
- Multivariate normality fails, so the Wilks p-values are approximate. The permutation test covers the first correlation only.
- At most 6 canonical pairs exist.

## References
- Hotelling, H. (1936). Relations between two sets of variates. Biometrika 28, 321-377.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
