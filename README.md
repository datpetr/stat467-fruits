# STAT 467 project: SkillCraft1 Master Table

Multivariate analysis of the SkillCraft1 Master Table dataset (UCI id 272). METU STAT 467, fall 2026, group 31: Petr Datsenko (project head), Elizaveta Polyakova, Samuil Datsenko.

Repository: https://github.com/datpetr/stat467-skillcraft

Deadline: upload to ODTUClass by Fri Dec 25, 2026, 23:59 (extended from Dec 18 by instructor email). Analysis freeze: Dec 17. Presentations: Jan 4–8, 2027 (exact date, time and venue to be announced).

Official project guideline from the instructor: [`STAT467_W04_Project_guideline.md`](docs/instructions/STAT467_W04_Project_guideline.md) (original: `STAT467_W04_Project_guideline.pdf`).

## Data
- Source: https://archive.ics.uci.edu/dataset/272/skillcraft1+master+table+dataset
- Paper: Thompson JJ, Blair MR, Chen L, Henrey AJ (2013). Video Game Telemetry as a Critical Tool in the Study of Complex Skill Learning. PLoS ONE 8(9): e75129. doi:10.1371/journal.pone.0075129
- `data/raw/SkillCraft1_Dataset.csv`: 3,395 players, 20 columns, missing values coded `?`.
- `data/processed/`: cleaned files written by module 01.
- Dataset citation: Blair M, Thompson J, Henrey A, Chen B (2013). SkillCraft1 Master Table Dataset. UCI Machine Learning Repository. doi:10.24432/C5161N. License: CC BY 4.0.

### Notes from the UCI page and the paper
- **Time unit.** Replay data are recorded in timestamps: about 88.5 per real second at "faster" game speed, so 1 timestamp is about 11.3 ms (UCI page). Rates "per timestamp" (SelectByHotkeys, AssignToHotkeys, UniqueHotkeys, MinimapAttacks, MinimapRightClicks, NumberOfPACs, TotalMapExplored, WorkersMade, UniqueUnitsMade, ComplexUnitsMade, ComplexAbilitiesUsed) become per minute when multiplied by 5,310 (88.5 × 60). Example: NumberOfPACs 0.0035 is about 19 PACs per minute. APM is already per minute.
- **ActionLatency and GapBetweenPACs are in timestamps, not milliseconds.** UCI labels them as ms, but the values only match the paper after conversion. ActionLatency mean 63.74 × 11.3 = 720 ms, against 719.94 ms in the paper (Figure S1). GapBetweenPACs mean 40.36 × 11.3 = 456 ms, against 0.46 s in the paper (Figure S5). A 64 ms latency would also be faster than human reaction time. On slides, give these in ms after conversion or say "timestamps".
- **PAC** (perception-action cycle): a screen fixation with at least one action. Fixations come from the dispersion-threshold algorithm of Salvucci and Goldberg (2000).
- **LeagueIndex** labels: 1 Bronze, 2 Silver, 3 Gold, 4 Platinum, 5 Diamond, 6 Master, 7 GrandMaster, 8 Professional.
- **GrandMaster (league 7, 35 games) is a mixed group.** The paper excluded it because it mixes casual and professional players, so its sample has 3,360 players and 7 leagues. Our GM-Pro group joins these 35 games with the 55 professional games, so it is not purely professional.
- **Professional games (league 8, 55 games)** were downloaded from gaming websites (GSL tournament, July-August 2011), not collected through the survey. This is why they have no Age, HoursPerWeek or TotalHours (see module 01).
- **One game per player.** Each row is a different player, which supports the independence assumption of the tests in modules 03-06.
- **Context, which limits generalization.** StarCraft 2 version 1.3.6, collected in 2011. Survey players came from 77 countries, were aged 16-44 (median 21) and almost all male (29 women). Games shorter than about 5 minutes or played slower than "faster" speed were excluded.

## Structure
```
data/raw/            original dataset, never edited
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
