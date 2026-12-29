# STAT 467 project: Date Fruit

Multivariate analysis of the Date Fruit dataset (Koklu et al.). METU STAT 467, fall 2026, group 31: Petr Datsenko (project head), Elizaveta Polyakova, Samuil Datsenko.

**Status (2026-12-29):** analysis done for the four methods (modules 01 to 04a); final notebook `notebooks/main_analysis.ipynb`; presentation in `presentation/`. Still open: rehearsals, the corresponding member and the upload.

**Questions**
1. Does width go with fruit length in every cultivar?
2. What is the mean vector of a cultivar, and do cultivars differ?
3. How many principal components describe width and colour?
4. How well can length be predicted, and does principal component regression help?

## Open items
1. **Dataset approval.** Date Fruit is approved (reported by Petr, 2026-12-09); the group was registered on SkillCraft1. Still to record: who approved it and where the message is kept. See `docs/decisions.md` D01.
2. **Deadline.** Upload by **Wednesday 6 January 2027, 23:59**. Online presentations are on 11 and 12 January; our slot is in the schedule file on ODTUClass.
3. **Corresponding member** (the only person who uploads) is not named yet.

## Course requirements (from the instructor, `docs/instructions/STAT467_Project_Guideline.pdf`)
These are the instructor's, not ours. Full ticklist: `docs/requirements_checklist.md`.
- 4 methods: EDA, inference about a mean vector, comparison of several multivariate means, PCA (and PCR). Factor analysis, classification, clustering and CCA were removed from the scope on 2026-12-15 (D23).
- No written report. A 15-minute oral presentation by the group, covering all slides, names of all members on the first slide.
- Upload to ODTUClass (not email), by the corresponding member only: presentation named `Stat 467 Project Presentation Group 31`, R/Python code, updated dataset.
- Own analysis; no copying from literature (checked with Turnitin). Add references and data sources.

## Layout
```
README.md                  this file
RECOMMENDATIONS.md         how we suggest to work (suggestions, not rules)
pyproject.toml             dependencies for `uv sync`
data/raw/                  original dataset (dates.csv) and its description
data/processed/            files written by module 01
docs/instructions/         course guideline (PDF)
docs/modules/              one brief per module: input, variables, steps, outputs, reference values
docs/conclusions/          one conclusion file per module (template inside)
docs/analysis_protocol.md  variable sets, decision rules when assumptions fail, test cheat sheet
docs/requirements_checklist.md, decisions.md, work_log.md, contribution_log.md, glossary.md, submission_checklist.md
src/datefruit/             functions: config, preprocessing, analysis, plotting
notebooks/                 module_XX_<name>.ipynb, one per module; main_analysis.ipynb is the final report
figures/                   saved figures
presentation/              outline, slide cards, timing, references, number trace
scripts/                   run_all.sh, build_submission.sh
tests/                     tests of the functions
```

## Quick start
```bash
uv sync
uv run pytest
bash scripts/run_all.sh        # runs every notebook in order
```
