# Module 04a conclusion: PCA and principal components regression

Owner: see `docs/modules/module_04a.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Find how many dimensions describe the 13 variables and whether they predict `MAJOR_AXIS`.

## Definitions
One sentence for each technical term used below.
- Eigenvalue: the variance carried by one principal component.
- Scree plot: eigenvalues in decreasing order, used to decide how many components to keep.
- Kaiser rule: keep components with an eigenvalue above 1 on a correlation matrix.
- Parallel analysis: keep components whose eigenvalue exceeds what random data would give.
- Loading: the weight of a variable in a component.
- Principal components regression: regression on the first k components instead of on the original variables.
- Cross-validated RMSE: the typical prediction error on held-out data.

## Results
One block per figure or table. Every number comes from your notebook.

### Eigenvalues and cumulative variance
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Scree plot with the parallel-analysis line
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Loadings of the first three components
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### VIF table
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### PCR cross-validation curve against OLS (same transform) and `MINOR_AXIS` alone (`figures/pca_and_pcr.png`)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- PCA describes linear structure only.
- The components are chosen without looking at the target, so they may miss what predicts `MAJOR_AXIS`.
- If cross-validation picks all 13 components, PCR gives no reduction.

## References
- Horn, J. L. (1965). A rationale and test for the number of factors in factor analysis. Psychometrika 30, 179-185.
- Pedregosa, F. et al. (2011). Scikit-learn: machine learning in Python. Journal of Machine Learning Research 12, 2825-2830.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
