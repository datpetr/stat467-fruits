# Setup guide: VS Code, Jupyter, uv and Git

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
