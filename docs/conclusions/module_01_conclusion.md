# Module 01 conclusion: Data cleaning

Owner: see `docs/modules/module_01.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Produce one trusted cleaned file that every other module can read.

## Definitions
One sentence for each technical term used below.
- Yeo-Johnson transform: a power transform with one parameter per variable that makes it closer to symmetric; it also works with zeros.
- Z-score: a value minus the mean, divided by the standard deviation.
- Skewness: how lopsided a distribution is; 0 is symmetric, positive means a long right tail.
- Variance inflation factor (VIF): how much a variable is explained by the other variables; large values mean duplicated information.
- Pixel: the unit of all length and area variables in this dataset.

## Results
One block per figure or table. Every number comes from your notebook.

### Data quality table (shape, missing values, duplicates, class counts)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Abnormal fruit (`MINOR_AXIS` 2.28 px) and its removal
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Variables kept and dropped, with the reason (`config.DROPPED`)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Skewness before and after the transform
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- The transform is fitted on all rows, so tests that use cross-validation carry a small leakage; the PCR module refits it inside each fold.
- The shape descriptors were excluded without testing each formula.
- Lengths are in pixels, not in physical units.

## References
- Yeo, I.-K., Johnson, R. A. (2000). A new family of power transformations to improve normality or symmetry. Biometrika 87(4), 954-959.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
