# STAT 467 project: Date Fruit

Multivariate analysis of the Date Fruit dataset (Koklu et al.). METU STAT 467, fall 2026, group 31: Petr Datsenko (project head), Elizaveta Polyakova, Samuil Datsenko.

**Status (2026-12-09): structure only.** Folders, module briefs, checklists and empty function stubs exist; no analysis code has been written. Each owner writes their own code (see `RECOMMENDATIONS.md`).

## Open items (not verified)
1. **Dataset approval.** The group is registered on SkillCraft1 (row 31 of the taken list). Date Fruit is a proposal; it was checked against the 32 groups of the taken list, but the instructor / assistant has not approved it and last year's list was not checked. Fallback: SkillCraft1. See `docs/decisions.md` D01.
2. **Deadline.** The guideline PDF in `docs/instructions/` says upload by **Dec 18, 11:59 PM**, no late submissions, orals Dec 21 to 25 (subject to change). An earlier README said Dec 25 "by instructor email"; the email is not in any file we hold. See D02 and the two timelines in `docs/modules/README.md`.
3. **Corresponding member** (the only person who uploads) is not named yet.

## Course requirements (from the instructor, `docs/instructions/STAT467_Project_Guideline.pdf`)
These are the instructor's, not ours. Full ticklist: `docs/requirements_checklist.md`.
- 8 methods: EDA, inference about a mean vector, comparison of several multivariate means, PCA and PCR, factor analysis and rotation, discrimination and classification, clustering, CCA (bonus).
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
src/datefruit/             functions (stubs): config, preprocessing, analysis, plotting
notebooks/                 module_XX_<name>.ipynb, one per module; main_analysis.ipynb is the final report
figures/                   saved figures
presentation/              outline, slide cards, timing, references, number trace
scripts/                   run_all.sh, build_submission.sh
tests/                     smoke test
```

## Quick start
```bash
uv sync
uv run pytest
bash scripts/run_all.sh        # once the modules exist
```
