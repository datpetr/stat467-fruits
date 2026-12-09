# Liza: PCA, discriminant analysis and the deck

Work guide, 12 Dec 2026. A suggestion, not a set of strict rules.

Liza has the smallest analysis share because she assembles the deck and presents the most slides. She owns the PCA and PCR and the LDA, and she builds the presentation from the slide cards that the others write.

> **Open items (not verified)**
> (1) Date Fruit is a proposal; the group is registered on SkillCraft1 and the instructor or assistant has not approved Date Fruit. Fallback: SkillCraft1. (2) The upload date is Dec 25 according to Petr; the guideline PDF says Dec 18, 11:59 PM and orals Dec 21 to 25, so confirm the date in writing and check the oral date. (3) The corresponding member is not named yet.

| When | Your action |
|---|---|
| Now / 12 Dec | Pull the repository, run `uv sync`, read `docs/analysis_protocol.md` and `presentation/outline.md`. Wait for Petr's module 01. |
| 13-14 Dec | Module 04a (PCA and PCR). Tell Sam how many components you keep; module 04b uses it. |
| 13-17 Dec | Module 05a (LDA). Write and push `cv_classifier` first, because Sam's QDA module calls it. |
| From 20 Dec | Start the deck from `presentation/outline.md`: one slide card per module (`presentation/slide_cards/`). Keep `presentation/number_trace.csv` up to date: slide, number, source cell. |
| By 23 Dec | Full deck, named `Stat 467 Project Presentation Group 31`, names of all members on slide 1, references slide. Run `bash scripts/build_submission.sh` and check `submission/`. |
| Before the oral date | Organise three timed rehearsals under 15 minutes; log them in `presentation/timing.md`. Everyone should present a meaningful part. |

## What depends on you

Module 05b (Sam) depends on your `cv_classifier`; module 04b (Sam) uses your component count. The deck depends on every module, so ask each owner for a finished slide card (question, three numbers with their source, one figure, one conclusion, terms to define) rather than rewriting their work.

## The data, the predictors and the variables

Date Fruit dataset (Koklu et al. 2021): 898 fruit images of 7 date varieties (cultivars), with 34 numeric attributes measured from the images and the label `Class`. No missing values, no duplicate rows. After removing one abnormal fruit (a SAFAVI with MINOR_AXIS 2.28 px) 897 rows remain. The source page does not say how the features were computed, so the meanings below are the usual reading of each name; check them against the paper before the slides.

| Role | Variables |
|---|---|
| Group (7 cultivars) | `Class`: BERHI 65, DEGLET 98, DOKOL 204, IRAQI 72, ROTANA 166, SAFAVI 199 (198 after cleaning), SOGAY 94 |
| Predictors, set P13 (13 continuous) | MINOR_AXIS, MeanRR, MeanRG, MeanRB, StdDevRR, StdDevRG, StdDevRB, SkewRR, SkewRG, SkewRB, KurtosisRR, KurtosisRG, KurtosisRB |
| Target of the regression (PCR) | MAJOR_AXIS |
| Discrete variable (course requirement) | AREA |
| Left out (19) | See the table below and `src/datefruit/config.py` |

| Variable | Meaning (suggested reading) |
|---|---|
| AREA | Number of pixels inside the fruit outline (a count, so discrete). Not a predictor, because it is strongly tied to MAJOR_AXIS. |
| MAJOR_AXIS | Length of the longer axis of the fruit outline, in pixels. The target of the PCR. |
| MINOR_AXIS | Length of the shorter axis of the outline, in pixels. The only size variable among the predictors. |
| MeanRR, MeanRG, MeanRB | Average of three colour measurements of the fruit image. What RR, RG and RB stand for is not stated on the source page. |
| StdDevRR, StdDevRG, StdDevRB | Spread (standard deviation) of the same three colour measurements. |
| SkewRR, SkewRG, SkewRB | Skewness (asymmetry) of the same three measurements. |
| KurtosisRR, KurtosisRG, KurtosisRB | Kurtosis (heaviness of the tails) of the same three measurements. |
| PERIMETER, EQDIASQ, CONVEX_AREA, SHAPEFACTOR_1, SHAPEFACTOR_2 | Left out: size-related, abs(r) 0.82 to 0.97 with MAJOR_AXIS, so they would leak the PCR target. |
| ECCENTRICITY, ASPECT_RATIO, ROUNDNESS, COMPACTNESS, SOLIDITY, EXTENT, SHAPEFACTOR_3, SHAPEFACTOR_4 | Left out: other shape descriptors of the same outline (formulas not tested here). |
| EntropyRR, EntropyRG, EntropyRB | Left out: very large variance inflation (91 to 317) and a scale from -1e8 to -1e11. |
| ALLdaub4RR, ALLdaub4RG, ALLdaub4RB | Left out: correlation 1.0 with MeanRR, MeanRG, MeanRB (duplicates). |

## Working rules for everyone (suggested)

Everything below is a recommendation from the project head's planning, not a strict rule. If the group prefers something else, change it and write the change in `docs/decisions.md`. Items marked **Course requirement** come from the instructor.

- **Course requirement:** the analysis is our own; nothing is pasted from the literature (Turnitin). The oral presentation is 15 minutes, given by the whole group, names of all members on slide 1, equal contribution. The corresponding member uploads through ODTUClass, not by email.
- Suggested: write the code in Python. Put functions in `src/datefruit/` and the story in your notebook. Use relative paths from the repository root and the constants in `src/datefruit/config.py`; the random seed is `config.SEED = 467`.
- Suggested: use `data/processed/clean_raw.csv` and `clean_z.csv` after module 01 is pushed. Leave `data/raw/dates.csv` untouched. If you think the cleaning should change, tell Petr and write it in `docs/decisions.md` before changing it.
- Suggested: alpha = 0.05. Report the actual p-values, including nonsignificant ones, and an effect size in meaningful units (pixels, colour units, accuracy against the baseline). Say in plain words what the hypothesis means for date fruit.
- Suggested: after each figure or table write three short lines: Observation, Statistical evidence, Conclusion.
- Suggested: reference values in the module briefs are a check, not a target. If your number differs, find out why. Do not tune your choices until the numbers match.
- Suggested: `git pull` before you start, commit only your own files, push at the end of a session. Ask Petr before changing shared files (`config.py`, the cleaned data, the protocol).
- Suggested: keep a one-line entry in `docs/work_log.md` per working session and fill your row in `docs/contribution_log.md`; it is the evidence of equal contribution that the guideline asks for.

> **Suggested review rule**
> A module is easier to defend when it has a runnable notebook, a check of the assumptions, a fitted model, an interpretable effect size and written limitations. A screenshot, an AI-written conclusion or a single p-value is not enough on its own. Whoever uses an assistant should be able to explain every line in the oral part.

## Setup: VS Code, Jupyter, uv and Git (suggested)

Do this once. It is a recommendation: if you already work another way (another editor, the terminal), keep it, as long as the project runs after `uv sync` and the notebooks open.

### 1. Install the tools

- Git: https://git-scm.com/downloads
- VS Code: https://code.visualstudio.com/
- uv (Python and package manager). macOS or Linux:

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows (PowerShell):

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen the terminal, then check that both commands answer:

```
git --version
uv --version
```

### 2. VS Code extensions

- **Jupyter** (`ms-toolsai.jupyter`): runs the notebooks inside VS Code. Needed.
- **Python** (`ms-python.python`): interpreter picker and code help.
- **Ruff** (`charliermarsh.ruff`): optional, marks style problems.

### 3. Get the project

```
git clone <repository-url>
cd stat467-skillcraft
uv sync
```

`uv sync` creates the folder `.venv` and installs the packages listed in `pyproject.toml`. The first time it can take a few minutes.

### 4. Open it in VS Code and pick the kernel

1. In the project folder run `code .` (or File, Open Folder). If VS Code asks whether you trust the authors, say yes; cells do not run in an untrusted workspace.
2. Open `notebooks/module_01_data_cleaning.ipynb`.
3. Click the kernel picker at the top right (or press Ctrl+Shift+P, Cmd+Shift+P on macOS, and run **Notebook: Select Notebook Kernel**). Choose Python Environments, then the one inside `.venv` (`.venv/bin/python`, on Windows `.venv\Scripts\python.exe`).
4. Run this in the first cell. Expected: `467 True`.

```
from datefruit import config
print(config.SEED, config.RAW.exists())
```

### 5. Check that everything works

```
uv run pytest
```

Expected: `2 passed`.

### 6. Daily Git routine

```
git pull
# work, run, save
git status
git add <your files>
git commit -m "module 04a: PCA scree and loadings"
git push
```

Suggested: add your own files by name instead of `git add -A`, so nobody commits someone else's work or a large output by mistake. If `git push` is rejected, run `git pull` first. If a merge conflict appears, do not delete anything; ask Petr.

### 7. Adding a package, running a notebook from the terminal

```
uv add <package-name>
uv run jupyter nbconvert --to notebook --execute --inplace notebooks/module_04a_pca_pcr.ipynb
```

After `uv add`, tell Petr: it changes `pyproject.toml` and `uv.lock` for everyone.

### 8. If something goes wrong

- `ModuleNotFoundError: datefruit`: the notebook uses the wrong kernel. Select the `.venv` kernel again, or run `uv sync`.
- No `.venv` in the kernel list: run `uv sync`, then reload VS Code (Ctrl+Shift+P, **Developer: Reload Window**).
- `uv` or `git` not found: close and reopen the terminal (on Windows, PowerShell).
- Cells do not run: check that the workspace is trusted.
- Anything else: copy the error text into the group chat and write it in `docs/work_log.md`.

### 9. Optional: an AI assistant inside VS Code

Optional and only a suggestion. You answer for every line in the oral part, so read what the assistant writes. Give it the module brief, name the files it may edit, and commit before and after a task so you can undo it.

**Claude Code.** Needs VS Code 1.94.0 or later and an Anthropic account: a paid Claude plan (Pro, Max, Ultra, Team or Enterprise) or a Claude Console account.

1. Open the Extensions view (Ctrl+Shift+X, Cmd+Shift+X on macOS), search for **Claude Code** and click Install. The extension ID is `anthropic.claude-code`. If it does not appear, restart VS Code or run **Developer: Reload Window**.
2. Open the panel: click the Spark icon at the top right of an open file, or press Ctrl+Shift+P and choose **Claude Code: Open in New Tab**, or click Claude Code in the status bar at the bottom right.
3. Sign in: choose a sign-in method on the screen that appears and finish the authorization in your browser.
4. Ask something: select code if you want to ask about it, type the request, press Enter. The permission mode at the bottom of the prompt box is **Manual** (shows a diff and waits for your approval), **Plan** (proposes a plan first) or **Accept edits** (edits without asking). Suggested while you are learning: Manual or Plan.
5. Typing `claude` in a terminal needs the separate command-line install described on the Claude Code setup page.

**Codex.**

1. Open the Extensions view and search for the extension with ID `openai.chatgpt` (Visual Studio Marketplace), then install it.
2. Sign in when the extension asks. The official page does not describe the sign-in options, so follow the prompts on the screen.
3. Open it with the Codex icon. If the icon is hidden, press Ctrl+Shift+P and run **Codex: Open Codex Sidebar**.
4. Open the project and ask Codex to explain code, make a focused change or debug something. Suggested: make a Git commit before and after each task.

Sources (read on 2026-12-09; the tools change, so check them): https://code.claude.com/docs/en/vs-code and https://learn.chatgpt.com/docs/codex/ide .

## Your modules

Open the brief for each of your modules: `docs/modules/module_04a.md`, `docs/modules/module_05a.md`. Each brief has the question, input, variables, suggested steps, output, what is compared with what, reference values.

## Final checklist (suggested)

- Every module has code, the cleaned input it used, a model or test output, a conclusion file and a slide card. Nonsignificant results are kept.
- Each person can explain their analysis and regenerate their results independently; the whole project runs in a fresh environment (`uv sync`, `bash scripts/run_all.sh`).
- For ODTUClass: presentation, code and updated dataset (guideline). Names of all members on the first slide. Confirm the official deadline and oral date with the instructor.
- Equal contribution is recorded in `docs/contribution_log.md`.

## References and files

- Repository: https://github.com/datpetr/stat467-skillcraft (check the name before sharing; the folder keeps its old name).
- In the repository: `docs/analysis_protocol.md` (variables, decision rules, cheat sheet), `docs/modules/` (one brief per module), `docs/requirements_checklist.md`, `docs/modules/README.md` (owners and dates), `RECOMMENDATIONS.md`.
- Course guideline: `docs/instructions/STAT467_Project_Guideline.pdf` (22.10.2026).
- Data: Date Fruit dataset, https://muratkoklu.com/datasets/ ; Koklu M., Kursun R., Taspinar Y.S., Cinar I. (2021), Mathematical Problems in Engineering, article 4793293, https://doi.org/10.1155/2021/4793293 (check the reference before the final slide).
