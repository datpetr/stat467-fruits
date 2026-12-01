# Module 07: Canonical correlation (method 8, bonus)

| | |
|---|---|
| Owner | Sam |
| Start | Dec 10 |
| Deadline | Dec 15 (internal). Dropped if not delivered; nothing else depends on it. |
| Course method | CCA |

## Objective
Is play behaviour linked to practice time and age?

## Input
`data/processed/clean_raw.csv`.

## Tasks
- [ ] Filter: leagues 1 to 7, Age, HoursPerWeek and TotalHours present, TotalHours at most 50,000, HoursPerWeek at most 100. Log the row count at each filter (`prepare_cca_input`).
- [ ] Transform both sets.
- [ ] Run CCA, sequential Wilks tests, loadings, redundancy (`run_cca`).

## Deliverables
- Tables in the notebook
- `docs/conclusions/module_07_conclusion.md` (interpretation checked by Petr)

## Acceptance values (pilot run)
n about 3,324. First canonical correlation about 0.47. Loadings: APM, ActionLatency, SelectByHotkeys against TotalHours (and HoursPerWeek, Age). Redundancy under 10 percent.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.
