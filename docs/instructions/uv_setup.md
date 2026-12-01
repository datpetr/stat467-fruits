# uv environment and Jupyter setup

Repository: https://github.com/datpetr/stat467-skillcraft

Run all commands in a terminal: Terminal on macOS, PowerShell on Windows.

## 1. Install uv (once)
Official page: https://docs.astral.sh/uv/getting-started/installation/

macOS:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Windows (PowerShell):
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Close and reopen the terminal, then check: `uv --version`.

Alternatives: `brew install uv` (macOS), `winget install --id=astral-sh.uv -e` (Windows).

## 2. Clone the repository
GitHub account, invitation and login: see [`github_setup.md`](github_setup.md).
```bash
mkdir -p ~/Documents/private/projects && cd ~/Documents/private/projects
git clone https://github.com/datpetr/stat467-skillcraft.git
cd stat467-skillcraft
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

## 4. Jupyter in the browser
Register the environment as a kernel (once):
```bash
uv run ipython kernel install --user --name=project-kernel
```
Start:
```bash
uv run jupyter lab
```
Open your module notebook `notebooks/module_XX_<name>.ipynb` and select the kernel `project-kernel` (Kernel > Change Kernel).

## 5. Jupyter in VS Code (Python)
Docs: https://code.visualstudio.com/docs/datascience/jupyter-notebooks
1. Install VS Code (https://code.visualstudio.com/) and the extensions **Jupyter** and **Python**.
2. File > Open Folder: the `stat467-skillcraft` folder.
3. Open your module notebook `notebooks/module_XX_<name>.ipynb`.
4. Click **Select Kernel** in the top right (or run the command **Notebook: Select Notebook Kernel**).
5. Choose the `.venv` interpreter (`.venv/bin/python` on macOS, `.venv\Scripts\python.exe` on Windows) or `project-kernel`.
6. Run a cell with Shift+Enter.

If the kernel is not listed: run `uv sync`, then reload the VS Code window (Command Palette > Developer: Reload Window).

## 6. R in a Jupyter notebook (optional)
The project is written in Python. Use R only in a separate notebook, because one notebook runs on one kernel.

Docs: https://irkernel.github.io/installation
1. Install R from https://www.r-project.org.
2. IRkernel needs the `jupyter` command on `PATH`. Start R from the project folder with `uv run R`, so the project's Jupyter is found.
3. In the R console:
   ```r
   install.packages('IRkernel')
   IRkernel::installspec()
   ```
4. Restart VS Code. In the notebook open **Select Kernel** > **Select Another Kernel...** > **Jupyter Kernel** > **R**.

## 7. Add a package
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

## 8. Run code
```bash
uv run python -c "from skillcraft import config; print(config.SEED)"
uv run ruff format .
uv run ruff check .
uv run pytest
```
