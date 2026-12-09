# Module 05b conclusion: Quadratic discriminant analysis

Owner: see `docs/modules/module_05b.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Check whether allowing different covariance matrices improves the classification.

## Definitions
One sentence for each technical term used below.
- Quadratic discriminant analysis: like LDA but with one covariance matrix per class.
- Regularised discriminant analysis: blends the class and pooled covariance matrices to stabilise the estimate.
- Parameters per class: a covariance matrix of p variables has p(p+1)/2 parameters, so QDA needs many fruit per class.

## Results
One block per figure or table. Every number comes from your notebook.

### LDA against QDA: cross-validated accuracy, APER, AER
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Regularised version
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Confusion matrix for the better model
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- QDA estimates more parameters; the smallest class has 65 fruit.
- Same dataset and same cross-validation folds as LDA, so the difference is small and noisy.

## References
- Pedregosa, F. et al. (2011). Scikit-learn: machine learning in Python. Journal of Machine Learning Research 12, 2825-2830.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
