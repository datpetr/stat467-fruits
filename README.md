# STAT 467 project: SkillCraft1 Master Table

Multivariate analysis of the SkillCraft1 Master Table dataset (UCI id 272). METU STAT 467, fall 2026, group 31: Petr Datsenko (project head), Elizaveta Polyakova, Samuil Datsenko.

Repository: https://github.com/datpetr/stat467-skillcraft

Deadline: upload to ODTUClass by Fri Dec 25, 2026, 23:59 (extended from Dec 18 by instructor email). Analysis freeze: Dec 17. Presentations: Jan 4–8, 2027 (exact date, time and venue to be announced).

Official project guideline from the instructor: [`STAT467_W04_Project_guideline.md`](docs/instructions/STAT467_W04_Project_guideline.md) (original: `STAT467_W04_Project_guideline.pdf`).

## Data
Full description (UCI page, variable list, notes from the paper, our corrections): [`data/raw/README.md`](data/raw/README.md).

- Source: https://archive.ics.uci.edu/dataset/272/skillcraft1+master+table+dataset
- Dataset citation: Blair M, Thompson J, Henrey A, Chen B (2013). SkillCraft1 Master Table Dataset. UCI Machine Learning Repository. doi:10.24432/C5161N. License: CC BY 4.0.
- Paper: Thompson JJ, Blair MR, Chen L, Henrey AJ (2013). Video Game Telemetry as a Critical Tool in the Study of Complex Skill Learning. PLoS ONE 8(9): e75129. doi:10.1371/journal.pone.0075129
- `data/raw/SkillCraft1_Dataset.csv`: 3,395 games, one per player, 20 columns, missing values coded `?`.
- `data/processed/`: cleaned files written by module 01.
- Variables: GameID (identifier), LeagueIndex (1-8, Bronze to Professional; grouped by `preprocessing.league_group`: leagues 1-6 alone, 7 and 8 together), 3 background variables (Age, HoursPerWeek, TotalHours) and 15 behaviour variables from the game replay (APM to ComplexAbilitiesUsed).

Things to get right on the slides:
- **Units.** Most behaviour variables are counts per replay timestamp. 88.5 timestamps = 1 second, so multiply by 5,310 for a rate per minute. **ActionLatency and GapBetweenPACs are in timestamps, not milliseconds** as UCI says: multiply by 11.3 for ms (mean latency about 720 ms, as in the paper). UniqueHotkeys, TotalMapExplored and UniqueUnitsMade are counts per game, not per timestamp.
- **PAC** (perception-action cycle): a screen fixation with at least one action.
- **Professional games (league 8)** come from tournament replays, not the survey, so they have no Age or hours data.
- **GrandMaster (league 7)** mixes casual and professional players (the paper excluded it), so GM-Pro is not purely professional.

## Structure
```
data/raw/            original dataset (never edited) and its description README.md
data/processed/      clean_raw.csv, clean_z.csv, cleaning_log.csv
docs/modules/        one file per module: objective, tasks, deliverables, deadlines
docs/instructions/   official project guideline, uv setup, git workflow
docs/conclusions/    one conclusion file per module
src/skillcraft/      config.py, preprocessing.py, analysis.py, plotting.py
notebooks/           module_XX_<name>.ipynb (one per module), main_analysis.ipynb (final report)
figures/             saved figures (png, 300 dpi)
tests/               smoke tests
pyproject.toml       dependencies and tool settings
uv.lock              locked versions, identical for everyone
SKILL.md             coding, writing and git rules
CONTRIBUTING.md      short version of the rules
```

## Start
The project folder is `~/Documents/private/projects/stat467-skillcraft`.
```bash
mkdir -p ~/Documents/private/projects && cd ~/Documents/private/projects
git clone https://github.com/datpetr/stat467-skillcraft.git
cd stat467-skillcraft
uv sync
uv run ipython kernel install --user --name=project-kernel
uv run jupyter lab
```
Instructions (English): [`uv_setup.md`](docs/instructions/uv_setup.md), [`github_setup.md`](docs/instructions/github_setup.md), [`git_workflow.md`](docs/instructions/git_workflow.md), [`team_tools.md`](docs/instructions/team_tools.md). Russian guide: [`onboarding_ru.md`](docs/instructions/onboarding_ru.md) and `STAT467_instruction_ru.pdf`. Everyone works only on `master`. No branches.

## Modules and owners
| Module | Method | Owner | Deadline |
|---|---|---|---|
| [01](docs/modules/module_01.md) | Data cleaning | Petr | Dec 3 |
| [02](docs/modules/module_02.md) | EDA | Sam | Dec 6 |
| [03a](docs/modules/module_03a.md) | Assumptions: Mardia, outliers, Box's M | Sam | Dec 10 |
| [03b](docs/modules/module_03b.md) | Hotelling T2, MANOVA | Petr | Dec 10 |
| [04a](docs/modules/module_04a.md) | PCA, PCR | Liza | Dec 8 |
| [04b](docs/modules/module_04b.md) | Factor analysis | Sam | Dec 11 |
| [05a](docs/modules/module_05a.md) | LDA | Liza | Dec 13 |
| [05b](docs/modules/module_05b.md) | QDA, within-k accuracy | Sam | Dec 13 |
| [06](docs/modules/module_06.md) | Clustering | Petr | Dec 13 |
| [07](docs/modules/module_07.md) | CCA (bonus) | Sam | Dec 15 |
| [09](docs/modules/module_09.md) | Presentation | Liza, all | Dec 17-24, upload Dec 25 |

Review of all modules by Petr: Dec 14-16. Freeze: Dec 17.

## Rules
Read [`SKILL.md`](SKILL.md) before the first commit. The code in `src/skillcraft/` is a skeleton: each owner writes the functions of their own module, and the docstrings state the values to reproduce.
