#!/usr/bin/env bash
# Suggested: collect what the guideline asks to upload. Run from the repository root after the slides exist.
# Guideline: presentation file named "Stat 467 Project Presentation Group 31", the code, the updated dataset.
set -e
mkdir -p submission
cp "presentation/Stat 467 Project Presentation Group 31.pptx" submission/ 2>/dev/null || echo "slides not found"
cp data/processed/clean_raw.csv submission/
zip -r submission/code.zip src notebooks scripts pyproject.toml README.md -x "*.ipynb_checkpoints*"
ls -l submission
