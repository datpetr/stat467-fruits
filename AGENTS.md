# STAT 467 Date Fruit project (instructions for Codex and other agents)

Before any work in this repository, read and follow `.claude/skills/datefruit-project/SKILL.md` (ignore its YAML header). It is the single source of the project rules: what to read first, where every file goes, how to do and write the analysis, and how to pull, commit and push. Do not duplicate or contradict it here.

Short version:
- `git pull` first; add files by name; commit as `module XX: ...`; push at the end; never force-push.
- `data/raw/` is read-only; `data/processed/` is written only by module 01.
- Functions in `src/datefruit/`, one notebook per module in `notebooks/`, figures in `figures/`, results in `docs/conclusions/module_XX_conclusion.md`.
- Use `uv run`, `config.SEED`, and numbers that come from notebook cells only.

## Chart rules (every figure, every slide)
- Use plain names everyone understands ("Light fruit", "Dark fruit", cultivar names). Never "cluster 1", "cluster 2" or "group 0".
- Use the one palette in `src/datefruit/plotting.py`; never type hex codes. Blue = light fruit, orange = dark fruit, green = medium dark; cultivars use `plotting.CULTIVAR_COLORS`. Different things get different main colours; never grey some out just to highlight the chosen one.
- Full rules: section "Charts and labels" in `.claude/skills/datefruit-project/SKILL.md`.

