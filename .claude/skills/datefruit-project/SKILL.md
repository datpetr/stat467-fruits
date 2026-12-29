---
name: datefruit-project
description: Rules for the STAT 467 Date Fruit group project (group 31). Use for ANY work in this repository - writing analysis code, running or editing a notebook, saving a figure or table, writing a module conclusion or slide card, pulling or pushing with git, adding a package, or preparing the upload. It says where every file goes, what to read first, how to do each analysis, and how to commit, so all three members work the same way.
---

# Date Fruit project rules (STAT 467, group 31)

Everyone (Petr, Sam, Liza) and every assistant (Claude Code, Codex) follows this file. If a rule here conflicts with what you were asked, say so before acting. If you change a rule, write it in `docs/decisions.md`.

## 0. Before you do anything

**Start-of-work routine (do this every session, before writing anything).** Then tell the person, in a few lines: what already exists, what was done, and which part is theirs.

1. `git pull` (see section 7). Know who the person is (Petr, Sam or Liza); if unknown, ask; `git config user.name` is a hint.
2. See what exists and what was done:
   - `git log --oneline -15` and `docs/work_log.md` (who did what, which files);
   - the status table in section 10 of this file;
   - `docs/decisions.md` (open and proposed decisions that change the work);
   - `data/processed/` and `figures/` (which files exist) and the Status line at the top of each `docs/conclusions/module_XX_conclusion.md` (done, draft, not started).
3. Find the person's part: the owner table in `docs/modules/README.md` and the person's `team/<name>/` work guide give the modules and dates; section 10 gives the order and what each step waits for. Work only on the person's own modules unless the owner agrees. If a step the work depends on is not done (for example 03b needs 03a), say so and suggest what can be done meanwhile.
4. Build on what exists: reuse the finished modules' files and functions (`src/datefruit/`, `data/processed/`), do not redo or overwrite them. If something done earlier looks wrong, tell the person and log it in `docs/decisions.md`; do not silently change another person's module.
5. At the end of the session: update the status in section 10, add a line to `docs/work_log.md`, then commit and push (section 7).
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
- **Data file per method.** Tests and descriptive methods use `clean_z.csv`. EDA, PCR (transform refitted inside each CV fold) and intervals in original units use `clean_raw.csv`. Module 01 alone reads `data/raw/dates.csv`.
- **Seed and shuffling.** `config.SEED` (467) for anything random: permutations, bootstraps, CV splits, simulations. The raw and cleaned files are **sorted by class**, so every split, fold or "half" must be shuffled (stratified, `shuffle=True, random_state=config.SEED`); never use `head()` or the first rows as a sample.
- **Flagged outliers.** The 11 multivariate outliers are listed in `data/processed/flagged_outliers.csv` (`raw_row` = 0-based position in the raw file). For the robustness rerun drop exactly these with `preprocessing.drop_flagged(df)` (the list is also written in `docs/analysis_protocol.md` section 4); do not compute your own list. They are kept in the main analysis (D10). The cleaned files carry `raw_row` (D12), so match fruit by that column, never by position.
- **Assumptions.** Check them within each cultivar (module 03a), and when one fails use the decision table in `docs/analysis_protocol.md` section 3 and the non-normality rule in section 3b: CLT for means, confirmed by a bootstrap within each group; separate-covariance statistics when covariances differ (they do; label permutation is not valid then); cross-validation for prediction; no assumption for PCA. Always write the reasoning (why this remedy, which second method confirms it) in the conclusion file. Never choose a test by its p-value. Say it as: "assumption X fails (test, statistic); we therefore use Y and confirm with Z".
- **Effect sizes.** n is large, so p-values are tiny. Always add an effect size or practical size (eta2, mean difference in pixels, accuracy against baseline).
- **Robustness (once per module).** Rerun the key result (a) without the fruit flagged by the Mahalanobis rule and (b) with the abnormal fruit removed in module 01 kept, where it matters. Write "unchanged / changed" in the conclusion file.
- **Cross-validation.** Anything fitted (transform, PCA, scaler) is refitted inside each training fold. 5-fold stratified by `Class` unless the brief says otherwise.
- **Reference values** in each brief are only a check. If your number differs, find out why and write it in `docs/decisions.md`. Do not tune your result to match them.
- **Short code.** Code the author can explain in two minutes; every member answers for every line in the oral exam.
- **Dependencies.** 03b uses Box's M from 03a; 04a is independent. Modules 04b, 05a, 05b, 06 and 07 were removed from the scope and deleted (D23, D26).

## 3. How to write each result

Every figure and every table is followed by exactly three short lines:

- **Observation:** what is seen.
- **Statistical evidence:** the numbers (test, statistic, p, effect size, CI), each from the notebook.
- **Conclusion:** what it means for the question.

Define every technical term in one or two plain sentences (these are graded). Every number written anywhere must come from a notebook cell; no number from memory.

### Charts and labels (all modules)

- **Plain names.** A reader must understand a label without explanation: "Light fruit", "Dark fruit", "Safavi", "number of groups". Never "cluster 1", "cluster 2", "group 0", "class_3" or a bare variable code without saying what it is. If there are many groups, name each by its main cultivar and a plain property ("Mostly Safavi, brightness 52").
- **One palette.** Import colours from `datefruit.plotting`; never type hex codes in a notebook. Light fruit = blue, dark fruit (very dark) = orange, medium dark = green (`GROUP_COLORS`). Cultivars use `CULTIVAR_COLORS`. **Different things get different main colours** (groups, methods, values of k, branches of a tree); do not grey some out to highlight the chosen one. For groups ordered by brightness use `plotting.by_brightness(k)`. `INK` is only for reference lines, `NEUTRAL` only for background or reference data, `HEATMAP` for heatmaps.
- **Neutral by default (D33, D34).** Use `plotting.NEUTRAL` unless something needs highlighting, and highlight only what that chart itself shows (module 02: orange for Safavi and Iraqi only on the width-length charts). Highlighted names are also bold and the legend says what the colour means. This replaces the cultivar-colour rules above for new and edited charts.
- A colour keeps its meaning in every chart. Always add a legend or direct label, so colour is never the only clue.
- Titles say what the chart shows; axes say what is measured, with units.
- **Keep slide charts simple.** A slide chart makes one point and says it in the title ("Width goes with length even inside a cultivar", not "Correlations"). Use one panel and about 10 numbers or bars at most. Group variables that behave alike, for example average the RR, RG and RB channels, instead of showing all 13. Big grids (many panels, full correlation matrices, one histogram per variable) stay in the notebook as detail, not on a slide. Test: someone who has not seen the data gets the point in 5 seconds. Examples: `figures/skew_before_after.png`, `team/sam/corr_length_proposal.png`.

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
- 4 methods since 2026-12-15: EDA, mean vector, several means, PCA (and PCR). Factor analysis, classification, clustering and CCA were removed (D23).
- Upload to ODTUClass (never email) by the corresponding member only: slides named `Stat 467 Project Presentation Group 31`, code, updated dataset. Deadline Wednesday 6 January 2027, 23:59 (D22).
- Online presentation on 11 or 12 January 2027; our slot is in the schedule file on ODTUClass.
- References and data sources on a slide. Equal contribution.
- Module 04a includes both PCA and PCR (D29). For dataset approval and the corresponding member, see `docs/decisions.md` D01 and `docs/requirements_checklist.md`.

## 10. Next steps and why (update the status when a step is done; add the reason for any change)

Status as of 2026-12-22 (04a row only; other rows as of 2026-12-15). The order follows the dependencies, so nobody waits for another person. Scope reduced on 2026-12-15 (D23, D26): the modules 04b, 05a, 05b, 06 and 07 are deleted.

| # | Step | Owner | Why it comes now | Status |
|---|---|---|---|---|
| 1 | Module 01 cleaning: files in `data/processed/`, notebook, conclusion | Petr | Every other module reads `clean_raw.csv`, `clean_z.csv`, `flagged_outliers.csv`. | done, awaiting review |
| 2 | Review module 01 with the group (2 minutes); commit and push | Petr | Others must start from the same files. | open |
| 3 | 03a assumptions: normality, Mardia, Box's M, Levene; write which statistic to trust | Sam | Its result (normality fails, covariances differ) decides the method in 03b and 05b, using the rule in protocol 3b. | done, awaiting review (2026-12-14) |
| 3 | 02 EDA | Sam | Independent of 03a; reads `clean_raw.csv`; may send findings back to module 01 (log any change in `docs/decisions.md`). | done, awaiting review (2026-12-14) |
| 4 | 04a PCA and PCR | Liza | PCA summarizes the overlapping predictors. PCR evaluates prediction of length separately. | done; reviewed by Petr with Claude 2026-12-22 (rank check and assumptions table added, 20 tests pass); awaiting group explain-back. Small open points for Liza: add a row for pooling all cultivars to the assumptions table, fill `checked_by` in the number trace |
| 5 | 03b mean vectors and MANOVA | Petr | Uses the Box's M result of 03a. | done, awaiting review (2026-12-14) |
| - | 04b factor analysis, 05a LDA, 05b QDA, 06 clustering, 07 CCA | - | Removed from the scope (D23). | deleted (D26); still in the git history |
| 8 | Review, robustness reruns, explain-backs (Dec 20), freeze (Dec 21) | Petr | After the freeze no new analysis; the deck is built from the conclusion files. | open |
| 9 | Deck, number trace, rehearsals, upload (Dec 22 to 24) | Liza, corresponding member | Our own target, before the finals; official deadline Jan 6, 23:59; online talk on Jan 11 or 12. | open |

Open decisions that affect these steps: D06 (predictor set, proposed: keep P13). Corresponding member not named.

## 11. Timeline

Official deadline Wednesday 6 January 2027, 23:59 (D22), but we keep our earlier plan to finish before the finals: modules 02 to 04a delivered with their conclusion files by Dec 20; analysis frozen Dec 21 (no new analysis after it); deck by Dec 23; upload Dec 24. Online presentation on Jan 11 or 12. Details: `docs/modules/README.md`.
