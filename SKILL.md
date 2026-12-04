---
name: stat467-project-standard
description: Coding, writing and git rules for the STAT 467 SkillCraft1 project. Apply to every code change, notebook cell, conclusion file and commit, whether written by a person or an AI assistant.
---

# Project standard

For AI assistants: read this whole file and the owner's `docs/modules/module_XX.md` before writing anything. Edit only the files and functions the owner names.

These rules are strict. A change that breaks one of them is not merged into `master`.

## 1. uv only
- Install a package with `uv add <package>` (`uv add --dev <package>` for tools). Never run bare `pip install`.
- Run code with `uv run <command>`, for example `uv run pytest`, `uv run jupyter lab`.
- Never create `requirements.txt`. Dependencies live in `pyproject.toml` and `uv.lock`.
- Commit `pyproject.toml` and `uv.lock` together in the same commit.

## 2. Location, git: master only, no branches
- The project folder is `~/Documents/private/projects/stat467-skillcraft`. Create and clone it there and nowhere else. An AI assistant must create the project in that folder.
- Work only on `master`. Do not create, push or merge any other branch.
- Before starting work: `git pull --rebase origin master`.
- After finishing a unit of work: commit, `git pull --rebase origin master`, `git push origin master`.
- Edit only the files of your own module. Shared files (`config.py`, `pyproject.toml`, `uv.lock`, `main_analysis.ipynb`) are changed one person at a time: announce it in the group chat first, push right after.
- One commit = one change. Message format: `module 03: add box_m` (lower case, no full stop).

## 3. No AI slop
- No conversational filler, no generic introductions or conclusions, no emojis, no hype words, no vague summaries.
- Write facts, exact numbers and direct reasoning.
- Wrong: "This insightful plot reveals fascinating patterns." Right: "APM rises from 70 (Bronze-Silver) to 237 (GM-Pro)."

## 4. Human-level explanations
- Write code and text that its author can explain line by line in an oral exam.
- No obscure abstractions, no clever one-liners, no jargon the author would not use.
- If a term is technical (Mahalanobis distance, Wilks' lambda), define it once in the conclusion file in one sentence.

## 5. Single source of truth for code
- All data cleaning, statistical tests and plotting code lives in `src/skillcraft/`.
  - `preprocessing.py`: loading, cleaning, transforms.
  - `analysis.py`: tests and models.
  - `plotting.py`: figures.
- A function returns data (DataFrame, dict, number). It does not print, plot or write files, except `build_clean_datasets` and `save_figure`.
- Each module has its own notebook `notebooks/module_XX_<name>.ipynb`, edited by its owner only. `notebooks/main_analysis.ipynb` is the final assembled report, filled by Petr at the freeze.
- Short exploratory code (about 15 lines or less per cell) may be written in the module notebook. Anything longer, reused, or needed by another module goes to `src/` and is imported.
- Paths and constants come from `config.py`. No hard-coded paths or magic numbers in other files.
- Random operations use `config.SEED`.

## 6. Mandatory figure and table format
Every figure and every table, in the notebook and in `docs/conclusions/`, is followed by exactly these three parts:

1. **Observation:** what the figure or table shows, with variable names, axes and values.
2. **Statistical evidence:** exact numbers: test statistic, degrees of freedom, p-value, effect size, interval.
3. **Conclusion:** what the result means for the module's objective, in one or two sentences.

Report effect sizes (eta squared, Mahalanobis D, Wilks' lambda) next to every p-value. With n = 3,394, p-values alone carry no information.

## 7. Code style
- Format and lint before every commit: `uv run ruff format .` and `uv run ruff check .`.
- Type hints on every function. A docstring of one to three lines: what it returns and the expected reference value.
- Names in English, `snake_case` for functions and variables.
- Every number on a slide comes from a file in `figures/` or `data/processed/` or a notebook output.
