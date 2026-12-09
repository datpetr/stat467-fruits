# Petr: Cleaning, mean vectors and project control

Work guide, 09 Dec 2026. A suggestion, not a set of strict rules.

Petr starts with the cleaning, because every other module reads its output. After that he owns the mean-vector and MANOVA work and the clustering, and he reviews the other modules against their reference values.

> **Open items (not verified)**
> (1) Date Fruit is a proposal; the group is registered on SkillCraft1 and the instructor or assistant has not approved Date Fruit. Fallback: SkillCraft1. (2) The guideline PDF says upload by Dec 18, 11:59 PM, no late submissions; an earlier README claimed Dec 25 by instructor email that we cannot find. The tables below show both dates. (3) The corresponding member is not named yet.

| When (if upload is Dec 25) | If upload is Dec 18 | Your action |
|---|---|---|
| Now / 9-10 Dec | same | Ask bkoca@metu.edu.tr (or the assistant) to approve Date Fruit and confirm the upload date in writing. Name the corresponding member. Check that everyone can pull and push. |
| 10 Dec | 10 Dec | Finish module 01 (cleaning) and push `clean_raw.csv` and `clean_z.csv`. The others wait for it. |
| 11-15 Dec | 11-14 Dec | Module 06 (clustering) and module 03b (mean vectors, MANOVA). 03b needs the Box's M result from Sam (module 03a). |
| 16-18 Dec | 14-15 Dec | Review modules 02 to 06: rerun each notebook, compare with the reference values, ask each owner to explain their module in about 2 minutes. |
| 20 Dec | 15-16 Dec | Freeze the code and data. Write `conclusions.md` from the module conclusion files. Check `docs/requirements_checklist.md`. |
| 23-24 Dec | 17-18 Dec | Check the deck and the number trace with Liza. Make sure the corresponding member uploads (slides, code, updated dataset). |
| Before the oral date | 19-20 Dec | Three timed rehearsals under 15 minutes with the whole group. |

## What you are reviewing

Review the other modules in the same way for everyone. Suggested pairing so nobody only grades their own work: Petr reviews 02, 03a, 04a, 04b, 05a, 05b; Sam checks Petr's 03b; Liza checks Petr's 06 for the slides. These are suggestions; swap them freely.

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

Open the brief for each of your modules: `docs/modules/module_01.md`, `docs/modules/module_03b.md`, `docs/modules/module_06.md`. Each brief has the question, input, variables, suggested steps, output, what is compared with what, reference values and examiner questions.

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
