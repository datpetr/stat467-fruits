# Module 04b conclusion: Factor analysis and rotation

Owner: see `docs/modules/module_04b.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Check whether the colour and shape variables reduce to a few interpretable factors.

## Definitions
One sentence for each technical term used below.
- Factor: an unobserved variable that explains correlations between several observed ones.
- Communality: the share of a variable's variance explained by the factors.
- KMO: a 0 to 1 measure of whether the correlations suit factor analysis; above 0.6 is usually fine.
- Bartlett test: tests whether the correlation matrix is the identity; H0: no correlations.
- Varimax / promax: rotations that make loadings easier to read; promax allows correlated factors.
- Heywood case: an estimated communality at or above 1, a sign of too many factors.

## Results
One block per figure or table. Every number comes from your notebook.

### KMO and Bartlett
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Number of factors (Kaiser, parallel analysis, fit)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Loadings: varimax against promax (`figures/factor_loadings.png`)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Communalities and factor correlations
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- Maximum likelihood assumes multivariate normality, which fails here.
- With four factors one uniqueness is close to zero (near the boundary, not negative).
- KMO and Bartlett show the data suit factor analysis, not that the model is right.
- Naming the factors is an interpretation, not a test result.

## References
- Kaiser, H. F. (1958). The varimax criterion for analytic rotation in factor analysis. Psychometrika 23, 187-200.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
