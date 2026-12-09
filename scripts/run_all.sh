#!/usr/bin/env bash
# Suggested: run every module notebook in order from the repository root.
set -e
for nb in notebooks/module_01_*.ipynb notebooks/module_02_*.ipynb notebooks/module_03a_*.ipynb \
          notebooks/module_03b_*.ipynb notebooks/module_04a_*.ipynb notebooks/module_04b_*.ipynb \
          notebooks/module_05a_*.ipynb notebooks/module_05b_*.ipynb notebooks/module_06_*.ipynb \
          notebooks/module_07_*.ipynb notebooks/main_analysis.ipynb; do
  echo "Running $nb"
  uv run jupyter nbconvert --to notebook --execute --inplace "$nb"
done
