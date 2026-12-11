#!/usr/bin/env bash
# Collect what the guideline asks to upload. Run from the repository root after the slides exist.
# Guideline: presentation file named "Stat 467 Project Presentation Group 31", the code, the updated dataset.
set -e
slides="presentation/Stat 467 Project Presentation Group 31.pptx"
[ -f "$slides" ] || { echo "ERROR: slides not found: $slides" >&2; exit 1; }
rm -rf submission
mkdir -p submission
cp "$slides" submission/
cp data/processed/clean_raw.csv submission/
zip -r submission/code.zip src notebooks scripts tests data figures pyproject.toml uv.lock README.md \
  -x "*.ipynb_checkpoints*" "*__pycache__*" "*.DS_Store"
ls -l submission
