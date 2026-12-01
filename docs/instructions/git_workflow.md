# Git workflow (master only)

Repository: https://github.com/datpetr/stat467-skillcraft

The group uses one branch: `master`. Nobody creates, pushes or merges other branches.

## Repository setup (Petr, done once)
The repository was created from the project folder:
```bash
git init -b master
git add .
git commit -m "initial project structure"
git remote add origin https://github.com/datpetr/stat467-skillcraft.git
git push -u origin master
```
Collaborators (Liza, Sam) are added under Settings > Collaborators, or with the GitHub CLI:
```bash
gh api -X PUT repos/datpetr/stat467-skillcraft/collaborators/<USERNAME> -f permission=push
```
Account, invitation and login for the others: [`github_setup.md`](github_setup.md).

## Daily routine
1. Start: `git pull --rebase origin master`
2. Work on your module only.
3. Check: `uv run ruff format .`, `uv run ruff check .`, `uv run pytest`
4. Commit: `git add <your files>` then `git commit -m "module 03: add box_m"`
5. Share: `git pull --rebase origin master` then `git push origin master`

Commit and push at least once per working session. Small commits cause small conflicts.

## Rules that replace branches
- **Ownership:** each module has one owner (see `docs/modules/`). Edit only your own functions and files.
- **Shared files:** `config.py`, `pyproject.toml`, `uv.lock`, `notebooks/main_analysis.ipynb` (Petr only). Announce in the group chat before changing one and push right after.
- **Never force push.** No `git push --force`, no `git reset --hard` on shared commits.
- **Do not commit** `.venv/`, `__pycache__/`, notebook checkpoints (already in `.gitignore`).
- **Rejected push** ("non-fast-forward"): run `git pull --rebase origin master`, then push again.

## Conflicts
1. `git status` lists the files with conflicts.
2. Open the file, keep both sides where they are different work, remove the markers (`<<<<<<<`, `=======`, `>>>>>>>`).
3. `git add <file>` then `git rebase --continue`.
4. For the notebook: keep the version that has more content, re-run the changed cells, ask the other author to check.

## Undo a mistake
- Uncommitted change in a file: `git restore <file>`
- Last commit not yet pushed, wrong message: `git commit --amend -m "new message"`
- Commit already pushed: `git revert <commit>` creates a new commit that undoes it.
