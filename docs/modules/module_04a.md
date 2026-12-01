# Module 04a: PCA and PCR (method 4)

| | |
|---|---|
| Owner | Liza |
| Start | Dec 4 |
| Deadline | Dec 8 |
| Course method | PCA, PCR |

## Objective
How many dimensions describe the 15 variables, and can they predict league?

## Input
`data/processed/clean_z.csv`.

## Tasks
- [ ] Eigenvalues, percent variance, scree plot with the parallel-analysis line (`pca_summary`, `parallel_analysis`, `plot_scree`).
- [ ] Loadings of the first 4 components (`plot_loadings`).
- [ ] Biplot (`plot_biplot`).
- [ ] VIF table (`vif_table`).
- [ ] PCR 10-fold CV R2 for k = 1 to 15 predicting LeagueIndex (`pcr_cv`, `plot_pcr_cv`).

## Deliverables
- Tables in the notebook
- `figures/scree.png`, `biplot.png`, `pcr_cv.png`
- `docs/conclusions/module_04a_conclusion.md`

## Acceptance values (pilot run)
4 components (Kaiser and parallel analysis) explain about 67 percent. PC1 about 35 percent (speed axis: APM, ActionLatency, NumberOfPACs). Max VIF about 32 (APM). CV R2: 3 components about 0.56, full regression about 0.583.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
