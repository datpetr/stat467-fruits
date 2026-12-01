# Module 02: Exploratory data analysis (method 1)

| | |
|---|---|
| Owner | Sam |
| Start | Dec 4 |
| Deadline | Dec 6 (internal). Petr takes over on Dec 7 if not delivered. |
| Course method | EDA |

## Objective
Describe the data and show what had to be fixed before testing.

## Input
`data/processed/clean_raw.csv`, `data/processed/clean_z.csv`.

## Tasks
- [ ] Variable table: type, range, mean, SD, percent zeros, skew before and after (`variable_table`).
- [ ] Histograms before and after the transform (`plot_hist_before_after`).
- [ ] Correlation heatmap (`plot_corr_heatmap`).
- [ ] Boxplots of APM, SelectByHotkeys, NumberOfPACs, ActionLatency, ActionsInPAC by league4 (`plot_boxplots_by_league`).
- [ ] Mardia test (`mardia_test`) and Mahalanobis outliers (`mahalanobis_outliers`).
- [ ] Top 6 correlations.
- [ ] Data dictionary: one line per variable, from the UCI page.

## Deliverables
- `figures/` histograms, heatmap, boxplots
- Variable table and numbers as tables in the notebook
- `docs/conclusions/module_02_conclusion.md`

## Acceptance values (pilot run)
Variables with |skew| > 1: 11 before, 0 after. Mardia kurtosis z about 315 raw, about 34 after. About 50 Mahalanobis outliers (1.5 percent). Strongest correlation NumberOfPACs and ActionLatency, about -0.87.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
