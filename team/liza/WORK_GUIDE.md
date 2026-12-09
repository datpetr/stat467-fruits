# Liza: PCA, discriminant analysis and the deck

Work guide, 09 Dec 2026. A suggestion, not a set of strict rules.

Liza has the smallest analysis share because she assembles the deck and presents the most slides. She owns the PCA and PCR and the LDA, and she builds the presentation from the slide cards that the others write.

> **Open items (not verified)**
> (1) Date Fruit is a proposal; the group is registered on SkillCraft1 and the instructor or assistant has not approved Date Fruit. Fallback: SkillCraft1. (2) The guideline PDF says upload by Dec 18, 11:59 PM, no late submissions; an earlier README claimed Dec 25 by instructor email that we cannot find. The tables below show both dates. (3) The corresponding member is not named yet.

| When (if upload is Dec 25) | If upload is Dec 18 | Your action |
|---|---|---|
| Now / 9-10 Dec | same | Pull the repository, run `uv sync`, read `docs/analysis_protocol.md` and `presentation/outline.md`. Wait for Petr's module 01. |
| 11-14 Dec | 11-13 Dec | Module 04a (PCA and PCR). Tell Sam how many components you keep; module 04b uses it. |
| 12-16 Dec | 12-14 Dec | Module 05a (LDA). Write and push `cv_classifier` first, because Sam's QDA module calls it. |
| From 18 Dec | From 14 Dec | Start the deck from `presentation/outline.md`: one slide card per module (`presentation/slide_cards/`). Keep `presentation/number_trace.csv` up to date: slide, number, source cell. |
| By 23 Dec | By 17 Dec | Full deck, named `Stat 467 Project Presentation Group 31`, names of all members on slide 1, references slide. Run `bash scripts/build_submission.sh` and check `submission/`. |
| Before the oral date | 19-20 Dec | Organise three timed rehearsals under 15 minutes; log them in `presentation/timing.md`. Everyone should present a meaningful part. |

## What depends on you

Module 05b (Sam) depends on your `cv_classifier`; module 04b (Sam) uses your component count. The deck depends on every module, so ask each owner for a finished slide card (question, three numbers with their source, one figure, one conclusion, terms to define) rather than rewriting their work.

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

## Your modules

Open the brief for each of your modules: `docs/modules/module_04a.md`, `docs/modules/module_05a.md`. Each brief has the question, input, variables, suggested steps, output, what is compared with what, reference values and examiner questions.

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
