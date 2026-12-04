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
`data/processed/clean_raw_no_imputation.csv` (`config.CLEAN_RAW_NO_IMPUTATION`): `clean_raw.csv` without the PMM values, so the EDA describes observed values only. Z-scores are computed from this file in module 02 (`no_imputation_z`); `clean_z.csv` is not used.

## Tasks
- [x] Variable table: type, range, mean, SD, percent zeros, skew before and after (`variable_table`).
- [x] Histograms before and after the transform (`plot_hist_before_after`).
- [x] Correlation heatmap (`plot_corr_heatmap`).
- [x] Violin plots (replaced the boxplots) of APM, SelectByHotkeys, NumberOfPACs, ActionLatency, ActionsInPAC and TotalHours for the 7 league groups (`preprocessing.league_group`) and the 8 leagues (`league_names`) with the merged GM-Pro violin beside them, `plot_violins_by_league`. Kruskal-Wallis table for both (`league_differences`); GrandMaster against Pro (Mann-Whitney).
- [x] Top 6 correlations (`top_correlations`).
- [x] Data dictionary: one line per variable, from the UCI page.

## Deliverables
- `figures/` histograms, heatmap, violin plots (7 groups and 8 leagues)
- Variable table and numbers as tables in the notebook
- `docs/conclusions/module_02_conclusion.md`

## Acceptance values (pilot run)
Variables with |skew| > 1: 11 before, 0 after. Strongest correlation NumberOfPACs and ActionLatency, about -0.87.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [x] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [x] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [x] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
