# STAT 467 Date Fruit project

Before any work in this repository, read and follow `.claude/skills/datefruit-project/SKILL.md`. It says what to read first, where every file goes, how to do and write the analysis, and how to pull, commit and push.

Short version:
- `git pull` first; add files by name; commit as `module XX: ...`; push at the end; never force-push.
- `data/raw/` is read-only; `data/processed/` is written only by module 01.
- Functions in `src/datefruit/`, one notebook per module in `notebooks/`, figures in `figures/`, results in `docs/conclusions/module_XX_conclusion.md`.
- Use `uv run`, `config.SEED`, and numbers that come from notebook cells only.

## Chart rules (every figure, every slide)
- Use plain names everyone understands ("Light fruit", "Dark fruit", cultivar names). Never "cluster 1", "cluster 2" or "group 0".
- Use the one palette in `src/datefruit/plotting.py`; never type hex codes. Blue = light fruit, orange = dark fruit, green = medium dark; cultivars use `plotting.CULTIVAR_COLORS`. Different things get different main colours; never grey some out just to highlight the chosen one.
- Neutral by default (D33, D34): use `plotting.NEUTRAL` unless something needs highlighting, and highlight only what that chart itself shows. This replaces the cultivar-colour rule above for new and edited charts.
- Slide charts make one point, stated in the title: one panel, about 10 numbers at most; big grids stay in the notebook.
- Full rules: section "Charts and labels" in `.claude/skills/datefruit-project/SKILL.md`.

