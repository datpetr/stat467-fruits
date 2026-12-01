# Module 04b: Factor analysis and rotation (method 5)

| | |
|---|---|
| Owner | Sam |
| Start | Dec 7 |
| Deadline | Dec 11 (internal). Liza takes over on Dec 12 if not delivered. |
| Course method | Factor analysis |

## Objective
Find interpretable hidden skill dimensions.

## Input
`data/processed/clean_z.csv`.

## Tasks
- [ ] KMO and Bartlett's test (`kmo_bartlett`).
- [ ] Exclude variables with MSA below 0.5.
- [ ] Choose the number of factors with parallel analysis.
- [ ] Fit with varimax and promax (`fit_factor_model`, `plot_loadings`).
- [ ] Communalities and factor correlations.

## Deliverables
- Loading tables in the notebook
- `docs/conclusions/module_04b_conclusion.md`

## Acceptance values (pilot run)
KMO about 0.70. ActionsInPAC (MSA about 0.28) excluded. 3 factors, about 50 percent of variance: cycle speed, hotkey use, game knowledge. Promax removes the cross-loadings that varimax leaves. Factor correlations up to about |0.73|. Weak variables listed (communality at most 0.21).

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
