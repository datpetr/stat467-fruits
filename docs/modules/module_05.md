# Module 05: Discrimination and classification (method 6)

| | |
|---|---|
| Owner | Liza |
| Start | Dec 11 |
| Deadline | Dec 13 |
| Course method | LDA, QDA |

## Objective
Can behaviour predict league group, and where does it fail?

## Input
`data/processed/clean_z.csv`.

## Tasks
- [ ] LDA and QDA with 10-fold stratified CV (`cv_classifier`).
- [ ] Proportional and equal priors.
- [ ] Confusion matrix (`plot_confusion`).
- [ ] Accuracy within 0, 1 and 2 leagues on the 8-league target (`within_k_accuracy`).
- [ ] Discriminant plot and share of variance per discriminant function (`plot_discriminant`).

## Deliverables
- Tables in the notebook
- `figures/discriminant_plot.png`, `confusion_lda.png`
- `docs/conclusions/module_05_conclusion.md`

## Acceptance values (pilot run)
Majority baseline 41.9 percent. LDA CV about 66.2 percent. QDA about 63.1 percent. First discriminant function about 94 percent of between-group variance. 8 leagues: exact about 40 percent, within 1 league about 85 percent.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
