# Module 05b: Quadratic discriminant analysis and ordinal accuracy (method 6)

| | |
|---|---|
| Owner | Sam |
| Start | Dec 11 |
| Deadline | Dec 13 (internal). Liza takes over on Dec 14 if not delivered. |
| Course method | QDA |

## Objective
Does allowing different covariance matrices help, and how close are the misses on the 8-league target?

## Input
`data/processed/clean_z.csv`. The function `cv_classifier` from module 05a (Liza, pushed by Dec 11). Do not edit it: call it with `model='qda'`.

## Tasks
- [ ] QDA with 10-fold stratified CV and both priors, by calling `cv_classifier(model='qda')`.
- [ ] Compare QDA with LDA from module 05a in one table.
- [ ] Accuracy within 0, 1 and 2 leagues on the 8-league target (`within_k_accuracy`).
- [ ] Confusion matrix for the 8 leagues (`plot_confusion`).

## Deliverables
- Tables in the notebook `notebooks/module_05b_qda.ipynb`
- `docs/conclusions/module_05b_conclusion.md`

## Acceptance values (pilot run)
QDA CV about 63.1 percent (LDA about 66.2). 8 leagues: exact about 40 percent, within 1 league about 85 percent.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
