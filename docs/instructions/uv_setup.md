# uv environment and Jupyter setup

Run all commands in a terminal. On Windows use PowerShell.

## 1. Install uv (once)
macOS or Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Windows (PowerShell):
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Close and reopen the terminal, then check: `uv --version`.

## 2. Clone the repository
Clone into `~/Documents/private/projects`.
```bash
mkdir -p ~/Documents/private/projects && cd ~/Documents/private/projects
git clone <REPOSITORY_URL> stat467-skillcraft
cd stat467-skillcraft
git checkout master
```
Do not create a branch. The whole group works on `master`.

## 3. Create the environment
```bash
uv sync
```
This reads `pyproject.toml` and `uv.lock`, installs the Python version the project needs and creates `.venv/` with the exact locked package versions. Run it again after every `git pull` that changed `pyproject.toml` or `uv.lock`.

Check:
```bash
uv run pytest
```
Two tests pass.

## 4. Jupyter
Register the environment as a kernel (once):
```bash
uv run ipython kernel install --user --name=project-kernel
```
Browser:
```bash
uv run jupyter lab
```
Open `notebooks/main_analysis.ipynb` and select the kernel `project-kernel` (Kernel > Change Kernel).

VS Code: open the folder, open the notebook, click the kernel picker in the top right, choose `project-kernel`. If it is not listed, choose the interpreter `.venv/bin/python` (`.venv\Scripts\python.exe` on Windows).

## 5. Add a package
```bash
uv add <package>             # needed to run the analysis
uv add --dev <package>       # tools only (testing, linting, notebooks)
```
Then commit both files together:
```bash
git add pyproject.toml uv.lock
git commit -m "deps: add <package>"
git pull --rebase origin master
git push origin master
```
Tell the group, so everyone runs `uv sync`. Never use `pip install` and never create `requirements.txt`.

If `git pull --rebase` reports a conflict in `uv.lock`: resolve `pyproject.toml` first (keep both sets of dependencies), run `uv lock`, then `git add pyproject.toml uv.lock` and `git rebase --continue`.

## 6. Run code
```bash
uv run python -c "from skillcraft import config; print(config.SEED)"
uv run ruff format .
uv run ruff check .
uv run pytest
```
