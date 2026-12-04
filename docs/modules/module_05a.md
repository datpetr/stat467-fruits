# Module 05a: Linear discriminant analysis (method 6)

| | |
|---|---|
| Owner | Liza |
| Start | Dec 9 |
| Deadline | Dec 13 |
| Course method | LDA |

## Objective
Can behaviour predict league group, and where does it fail?

## Input
`data/processed/clean_z.csv`.

## Tasks
- [ ] LDA with 10-fold stratified CV (`cv_classifier`, `model='lda'`). Liza writes this function first and pushes it by Dec 11: module 05b calls it.
- [ ] Proportional and equal priors.
- [ ] Confusion matrix (`plot_confusion`).
- [ ] Discriminant plot and share of variance per discriminant function (`plot_discriminant`).

## Deliverables
- Tables in the notebook `notebooks/module_05a_lda.ipynb`
- `figures/discriminant_plot.png`, `confusion_lda.png`
- `docs/conclusions/module_05a_conclusion.md`

## Acceptance values (pilot run)
7 league groups (`preprocessing.league_group`) on the 13 `config.LEAGUE_VARS`: majority baseline 23.9 percent. LDA 10-fold CV about 39.9 percent (balanced 39.7), within one group about 86 percent. All 15 variables: about 39.8 percent. First discriminant function about 94 percent of between-group variance.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
