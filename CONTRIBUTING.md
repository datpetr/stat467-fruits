# Contributing

The full rules are in [`SKILL.md`](SKILL.md). This file is the short version.

0. The project folder is `~/Documents/private/projects/stat467-skillcraft`. Clone it there and nowhere else.
1. One module has one owner. Edit only your module's code (your functions in `src/skillcraft/`) and your files in `docs/`.
2. Work only on `master`. Do not create branches.
3. Start of work: `git pull --rebase origin master`.
4. End of work: `uv run ruff format .`, `uv run ruff check .`, `uv run pytest`, then commit, `git pull --rebase origin master`, `git push origin master`.
5. Install packages only with `uv add`. Commit `pyproject.toml` and `uv.lock` together.
6. Notebooks: work in your own `notebooks/module_XX_<name>.ipynb`. `main_analysis.ipynb` is edited by Petr only. Two people editing one notebook at once produces unreadable merge conflicts.
7. Figure or table in the notebook or a conclusion file: Observation, Statistical evidence, Conclusion.
8. AI assistant: give it `SKILL.md` at the start of every chat. See [`docs/instructions/team_tools.md`](docs/instructions/team_tools.md).
9. Questions about a module go to its owner. Questions about the plan go to Petr (project head).
