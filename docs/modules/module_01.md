# Module 01: Data cleaning

| | |
|---|---|
| Owner | Petr |
| Start | Dec 1 |
| Deadline | Dec 3 |
| Course method | - |

## Objective
One trusted dataset that every other module reads.

## Input
`data/raw/SkillCraft1_Dataset.csv` (3,395 rows, 20 columns, missing coded `?`).

## Tasks
- [ ] Read the file with `?` as missing (`preprocessing.load_raw`).
- [ ] Drop the 10 flagged GameIDs and log the reason for each (`drop_flagged_games`).
- [ ] League groups: 7 groups, only leagues 7 and 8 merged, computed from LeagueIndex (`league_group`, not stored).
- [ ] Missing-values table before and after cleaning (`missing_table`).
- [ ] Little's MCAR test (`little_mcar_test`).
- [ ] Yeo-Johnson transform and standardize the 15 behaviour variables (`yeo_johnson_standardize`).
- [ ] Write the three data files (`build_clean_datasets`).

## Deliverables
- `data/processed/clean_raw.csv`
- `data/processed/clean_z.csv`
- `data/processed/cleaning_log.csv`
- `docs/conclusions/module_01_conclusion.md`

## Acceptance values (pilot run)
3,385 rows (final run: 3,394, see the conclusion). Group sizes in the final run: 167 / 347 / 553 / 811 / 805 / 621 / 90. No missing values in the 15 behaviour variables. |skew| < 1 for all 15 after the transform. Little's test rejects (missingness depends on league), so Age, HoursPerWeek and TotalHours are used only in module 07.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
