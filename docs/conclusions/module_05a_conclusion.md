# Module 05a conclusion: Linear discriminant analysis

Owner: see `docs/modules/module_05a.md`. Status: not started. Suggested structure; keep what is useful.

## Objective
Measure how accurately the cultivar can be classified from size and colour.

## Definitions
One sentence for each technical term used below.
- Linear discriminant analysis: classifies by distance to the group means using one common covariance matrix.
- Cross-validation: repeated train and test splits that estimate accuracy on new data.
- Majority-class baseline: the accuracy of always guessing the largest class.
- Confusion matrix: counts of true class against predicted class.
- APER / AER: error on the training data and on held-out data.

## Results
One block per figure or table. Every number comes from your notebook.

### Baseline and LDA cross-validated accuracy
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Confusion matrix (`figures/confusion_matrices.png`)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Per-class sensitivity and specificity
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Hold-out APER and AER
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- The equal-covariance assumption fails (module 03a), so the score is judged by cross-validation, not by the model.
- Classes are unequal in size (65 to 204 fruit).
- All fruit come from one dataset; a new source could score lower.

## References
- Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. Annals of Eugenics 7, 179-188.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.
