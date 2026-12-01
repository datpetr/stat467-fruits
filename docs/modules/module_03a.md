# Module 03a: Distributional assumptions (method 2 support)

| | |
|---|---|
| Owner | Sam |
| Start | Dec 7 |
| Deadline | Dec 10 (internal). Petr takes over on Dec 11 if not delivered. |
| Course method | Multivariate normality, outliers, equality of covariance matrices |

## Objective
Do the data meet the assumptions behind Hotelling T2 and MANOVA, and which tests need care?

## Input
`data/processed/clean_raw.csv`, `data/processed/clean_z.csv`.

## Tasks
- [ ] Mardia skewness and kurtosis, before and after the transform (`mardia_test`).
- [ ] Squared Mahalanobis distances and outlier flags (`mahalanobis_outliers`).
- [ ] Box's M on the full data and on equal-size random subsets (`box_m`).
- [ ] One paragraph: what the results mean for module 03b (which statistic to trust).

## Deliverables
- Result tables in the notebook `notebooks/module_03a_assumptions.ipynb`
- `docs/conclusions/module_03a_conclusion.md`

## Acceptance values (pilot run)
Mardia kurtosis z about 315 raw, about 34 after the transform. About 50 Mahalanobis outliers (1.5 percent). Box's M rejects, covariances differ between leagues.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
