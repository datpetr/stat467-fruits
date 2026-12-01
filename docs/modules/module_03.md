# Module 03: Hotelling T2 and MANOVA (methods 2 and 3)

| | |
|---|---|
| Owner | Petr |
| Start | Dec 4 |
| Deadline | Dec 10 |
| Course method | Mean vector inference, several mean vectors |

## Objective
Do the leagues differ in average behaviour, and by how much?

## Input
`data/processed/clean_z.csv`.

## Tasks
- [ ] One-sample Hotelling T2 for each league4 group against the rest, and for 300 random rows against the rest (`hotelling_one_sample`).
- [ ] Simultaneous and Bonferroni confidence intervals for the Bronze-Silver group (`simultaneous_ci`, `plot_ci`).
- [ ] MANOVA with the four statistics (`manova_table`).
- [ ] Box's M on the full data and on equal-size random subsets (`box_m`).
- [ ] Univariate ANOVAs with eta squared (`anova_eta2`).
- [ ] Six pairwise two-sample T2 tests with Bonferroni (`pairwise_hotelling`).

## Deliverables
- Result tables in the notebook
- `figures/ci_plot.png`
- `docs/conclusions/module_03_conclusion.md`

## Acceptance values (pilot run)
Random 300 rows against the rest: p about 0.47 (no rejection). Wilks about 0.425, Pillai about 0.616. Box's M rejects. All 6 pairs significant. Eta squared: APM 0.44, ActionLatency 0.43, UniqueUnitsMade 0.02. Conclusion states that covariances differ, so Pillai is used, and that effect sizes matter because p-values are tiny at n = 3,385.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
