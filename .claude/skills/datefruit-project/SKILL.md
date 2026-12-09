---
name: datefruit-project
description: Rules for the STAT 467 Date Fruit group project (group 31). Use for ANY work in this repository - writing analysis code, running or editing a notebook, saving a figure or table, writing a module conclusion or slide card, pulling or pushing with git, adding a package, or preparing the upload. It says where every file goes, what to read first, how to do each analysis, and how to commit, so all three members work the same way.
---

# Date Fruit project rules (STAT 467, group 31)

Everyone (Petr, Sam, Liza) and every assistant (Claude Code, Codex) follows this file. If a rule here conflicts with what you were asked, say so before acting. If you change a rule, write it in `docs/decisions.md`.

## 0. Before you do anything

1. `git pull` (see section 7).
2. Find your module: `docs/modules/README.md` (owner table, dates). Work only on your own modules unless the owner agrees.
3. Read, in this order:
   1. `docs/modules/module_XX.md`: the brief (question, input, variables, steps, outputs, reference values, definition of done).
   2. `docs/analysis_protocol.md`: variable sets (P13), which rows and variables each method uses, what to do when an assumption fails, robustness, test cheat sheet.
   3. `src/datefruit/config.py`: paths, `SEED`, `PREDICTORS`, `DROPPED`. Never retype these; import them.
   4. `docs/conclusions/module_XX_conclusion.md`: the file you will fill.
   5. `team/<name>/` work guide, if you want your personal schedule.
4. Check what already exists in `src/datefruit/analysis.py` before writing a function (stubs exist for most methods).

## 1. Where every file goes (do not put files anywhere else)

| What | Where | Rule |
|---|---|---|
| Original data | `data/raw/dates.csv` | **Never edit or overwrite.** Read-only. |
| Cleaned data | `data/processed/` (`clean_raw.csv`, `clean_z.csv`, `cleaning_log.csv`) | Written **only by module 01**. Other modules only read it, via `config.CLEAN_RAW` / `config.CLEAN_Z`. |
| Reusable functions | `src/datefruit/` (`analysis.py`, `preprocessing.py`, `plotting.py`, `config.py`) | Functions go here, not copy-pasted in notebooks. Type hints, short docstring. |
| One notebook per module | `notebooks/module_XX_<name>.ipynb` (existing file names; do not rename or add new ones) | Tells the story: question, calls to `src/` functions, figure/table, Observation / Statistical evidence / Conclusion. |
| Final report notebook | `notebooks/main_analysis.ipynb` | Assembled by Sam after the freeze, from finished modules. Do not edit before. |
| Figures | `figures/<name>.png` (names are in the module brief, e.g. `pca_and_pcr.png`) | Save with `fig.savefig(config.FIGURES / "name.png", dpi=150, bbox_inches="tight")`. No figures in notebooks folder, repo root or Downloads. |
| Tables | shown in the notebook; if used on a slide also save to `figures/<module>_<table>.csv` (module 01 tables go to `data/processed/`) | One table, one name. |
| Module conclusion | `docs/conclusions/module_XX_conclusion.md` | Fill the existing file; do not create another. |
| Slide card | `presentation/slide_cards/module_XX.md` (copy `_template.md`) | One per module, when the module is done. |
| Numbers shown on slides | `presentation/number_trace.csv` | Columns: slide, number, source_file_or_notebook_cell, checked_by. |
| Deck | `presentation/` (named `Stat 467 Project Presentation Group 31`) | Built by Liza. |
| Decisions that change a rule, variable set, dataset, deadline | `docs/decisions.md` | New row, never erase old ones. |
| Terms defined for slides | `docs/glossary.md` | Add each term when a module is done. |
| Who did what | `docs/work_log.md` (one line per person per session), `docs/contribution_log.md` | Required: the course asks for equal contribution. |
| Scratch, tests of ideas, temp output | outside the repo, or in a folder git ignores | Never commit scratch. |
| Upload package | `submission/` (made by `scripts/build_submission.sh`, git-ignored) | Do not commit. |

Do not create new top-level folders. Do not commit `.venv`, `.ipynb_checkpoints`, `__pycache__`, `.claude/settings.local.json`, PDFs of drafts, or large outputs.

## 2. How to do the analysis

- **Our own work.** The instructor checks with Turnitin; pasted literature gives all members zero. Write own code and own wording. Cite sources in the References part of the conclusion file.
- **Variables.** Use `config.PREDICTORS` (P13). The exact variables, rows and groups per method are in `docs/analysis_protocol.md` section 2; follow that table. Do not add or drop variables silently; log it in `docs/decisions.md`.
- **Data file per method.** Tests and models use `clean_z.csv`. EDA, PCR (transform refitted inside each CV fold) and cluster profiles use `clean_raw.csv`. Module 01 alone reads `data/raw/dates.csv`.
- **Seed.** `config.SEED` (467) for anything random: permutations, bootstraps, CV splits, k-means, simulations.
- **Assumptions.** Check them (module 03a), and when one fails use the decision table in `docs/analysis_protocol.md` section 3. Never choose a test by its p-value. Say it as: "assumption X fails (test, statistic); we therefore use Y and confirm with Z".
- **Effect sizes.** n is large, so p-values are tiny. Always add an effect size or practical size (eta2, mean difference in pixels, accuracy against baseline).
- **Robustness (once per module).** Rerun the key result (a) without the fruit flagged by the Mahalanobis rule and (b) with the abnormal fruit removed in module 01 kept, where it matters. Write "unchanged / changed" in the conclusion file.
- **Cross-validation.** Anything fitted (transform, PCA, scaler) is refitted inside each training fold. 5-fold stratified by `Class` unless the brief says otherwise.
- **Reference values** in each brief are only a check. If your number differs, find out why and write it in `docs/decisions.md`. Do not tune your result to match them.
- **Short code.** Code the author can explain in two minutes; every member answers for every line in the oral exam.
- **Dependencies.** Module dependencies: 03b uses Box's M from 03a; 05b calls `cv_classifier` from 05a (push 05a first); 04b uses the component count from 04a; CCA starts only after the others.

## 3. How to write each result

Every figure and every table is followed by exactly three short lines:

- **Observation:** what is seen.
- **Statistical evidence:** the numbers (test, statistic, p, effect size, CI), each from the notebook.
- **Conclusion:** what it means for the question.

Define every technical term in one or two plain sentences (these are graded). Every number written anywhere must come from a notebook cell; no number from memory.

## 4. Finishing a module (definition of done)

- [ ] Functions are in `src/datefruit/`; notebook runs top to bottom (`uv run jupyter nbconvert --to notebook --execute --inplace notebooks/<file>.ipynb`) with outputs saved.
- [ ] Figures saved in `figures/` with the names from the brief.
- [ ] `docs/conclusions/module_XX_conclusion.md` filled: Observation / Statistical evidence / Conclusion per block, the Module conclusion (3 to 5 sentences, numbers from the results above), Limitations and References checked. Status line set to done.
- [ ] `presentation/slide_cards/module_XX.md` written; new rows added to `presentation/number_trace.csv`.
- [ ] Terms added to `docs/glossary.md`.
- [ ] Robustness rerun noted in the conclusion file.
- [ ] `uv run pytest` passes.
- [ ] One line added to `docs/work_log.md`; `docs/contribution_log.md` updated.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## 5. Notebook rules

- Select the `.venv` kernel (`.venv/bin/python`). First cell: `from datefruit import config`.
- One notebook per module, named as the existing file. Never rename it (`scripts/run_all.sh` depends on the names).
- Import functions from `datefruit`; do not define long functions in cells.
- Restart and run all before committing. No stale outputs, no errors, no absolute paths (use `config`).
- Do not commit a notebook whose only change is kernel metadata.

## 6. Environment

- `uv sync` once, then `uv run ...` for everything (`uv run pytest`, `uv run jupyter ...`). Do not use pip or conda.
- Adding a package: `uv add <package>`, then **tell Petr**: it changes `pyproject.toml` and `uv.lock` for everyone.
- Setup help: `docs/setup_guide.md`.

## 7. Git: pull, commit, push

```
git pull                      # start of every session
# work
git status
git add <your files by name>  # never git add -A
git commit -m "module 04a: PCA scree and loadings"
git push                      # end of every session
```

- Commit message starts with the module id (`module 03b: ...`), or `docs:` / `presentation:` / `infra:` for non-module work. Present tense, one line.
- Add files by name. Do not commit another person's files or files outside the table in section 1.
- Work on `master`; use a branch only for something risky. Small commits, push at the end of each session.
- Push rejected: `git pull`, then push again. Merge conflict: **do not delete anything or force-push; ask Petr.**
- Never `git push --force`, `git reset --hard`, or rewrite history.
- Shared files (`config.py`, `pyproject.toml`, `uv.lock`, `README.md`, `docs/decisions.md`, `docs/modules/README.md`) change only with a note in `docs/decisions.md`. In `analysis.py` edit only your own functions.
- Commit before and after an assistant task so it can be undone.
- Co-author line: if an assistant wrote or changed the code, end the commit message with the assistant's co-author trailer.

## 8. Using an assistant (Claude Code or Codex)

- Give it the module brief, and name the files it may edit (your notebook, your functions in `src/`, your conclusion file, your slide card). Nothing else.
- Use Manual or Plan mode while learning; read every diff. You answer for every line.
- The assistant follows this file, does not invent numbers, and runs the notebook to get them.
- The guideline does not ask to declare AI use; ask the instructor if unsure.

## 9. Course requirements (the instructor's, not ours to change)

- No written report; 15-minute oral presentation by the whole group; all names on slide 1; all slides covered by the group.
- 8 methods: EDA, mean vector, several means, PCA and PCR, factor analysis, discrimination and classification, clustering, CCA (bonus).
- Upload to ODTUClass (never email) by the corresponding member only: slides named `Stat 467 Project Presentation Group 31`, code, updated dataset.
- References and data sources on a slide. Equal contribution.
- Open items (dataset approval, deadline, corresponding member): `docs/decisions.md` D01, D02 and `docs/requirements_checklist.md`.

## 10. Timeline

Analysis frozen Dec 21 (no new analysis after it); deck Dec 22 to 23; rehearsals Dec 23 to 24; upload Dec 25. Modules 02 to 07 delivered with their conclusion files by Dec 17. Details: `docs/modules/README.md`.
