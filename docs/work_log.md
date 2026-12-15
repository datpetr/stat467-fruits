# Work log

One dated line per person per working session: who, what, which files. Suggested, short.

| Date | Who | What | Files |
|---|---|---|---|
| 2026-12-09 | Petr + Claude | New project structure created (structure only) | whole repo |
| 2026-12-09 | Petr + Claude | Module 01 cleaning: functions, notebook run, 3 processed files, conclusion, slide card | src/datefruit/preprocessing.py, notebooks/module_01_data_cleaning.ipynb, data/processed/, docs/conclusions/module_01_conclusion.md, presentation/slide_cards/module_01.md |
| 2026-12-11 | Petr + Claude | Fixed audit findings: leakage reasons, raw_row matching, in-fold transform, method plans for 03a to 07, submission script | src/datefruit/, tests/, notebooks/module_01_data_cleaning.ipynb, data/processed/, docs/, presentation/, scripts/build_submission.sh |
| 2026-12-11 | Petr + Claude | Module 06 clustering: functions, notebook, figure, conclusion, slide card | src/datefruit/analysis.py, notebooks/module_06_clustering.ipynb, figures/, docs/conclusions/module_06_conclusion.md, presentation/ |
| 2026-12-11 | Petr + Claude | Dark subtypes tested and written up; plain chart labels; shared palette and chart rules | src/datefruit/plotting.py, notebooks/module_01 and 06, docs/, presentation/, AGENTS.md, CLAUDE.md, SKILL.md |
| 2026-12-11 | Petr + Claude | Module 03b steps 1-2: DOKOL mean intervals ($T^2$, Bonferroni, bootstrap) | src/datefruit/analysis.py, tests/test_mean_vectors.py, notebooks/module_03b_mean_vectors_manova.ipynb, figures/, docs/conclusions/module_03b_conclusion.md |
| 2026-12-13 | Petr + Claude | Module 03b steps 3-5: two-sample $T^2$, MANOVA, bootstrap Wald, Welch ANOVA, pairs, robustness; 03a evidence still to add | src/datefruit/analysis.py, tests/test_mean_vectors.py, notebooks/module_03b_mean_vectors_manova.ipynb, figures/, docs/, presentation/ |
| 2026-12-14 | Sam + Codex | Module 02 EDA: variable summary, collinearity, cultivar distributions, robustness checks and research questions | src/datefruit/, notebooks/module_02_eda.ipynb, figures/, docs/conclusions/module_02_conclusion.md, presentation/ |
| 2026-12-14 | Sam + Codex | Module 03a: within-cultivar normality, covariance checks, sensitivity reruns and the evidence for Module 03b | src/datefruit/, notebooks/module_03a_assumptions.ipynb, figures/mvn_qq.png, docs/conclusions/module_03a_conclusion.md, presentation/ |
| 2026-12-14 | Sam + Codex | Module 03a: compact raw-to-transformed comparisons and expandable diagnostic detail | notebooks/module_03a_assumptions.ipynb |
| 2026-12-14 | Sam + Codex | Module 03a: separate raw and transformed columns with highlighted signed changes | notebooks/module_03a_assumptions.ipynb |
| 2026-12-14 | Sam + Codex | Module 03a: bold changes and consistent cultivar colours across tables and Q–Q plots | notebooks/module_03a_assumptions.ipynb, src/datefruit/plotting.py |
| 2026-12-14 | Sam + Codex | Module 03a: short descriptions and null and alternative hypotheses for the assumption tests | notebooks/module_03a_assumptions.ipynb |
| 2026-12-14 | Petr + Claude | Module 03b: Box's M and normality evidence from 03a added, status done | notebooks/module_03b_mean_vectors_manova.ipynb, docs/conclusions/module_03b_conclusion.md, presentation/slide_cards/module_03b.md |
| 2026-12-14 | Petr + Claude | Module 06: check of how the number of groups depends on the variables; "colour groups" wording (D21) | src/datefruit/analysis.py, notebooks/module_06_clustering.ipynb, figures/, docs/, presentation/ |
| 2026-12-15 | Sam + Codex | Module 02: compare length correlations within cultivars, redesign the heatmaps and document the PCR baseline | notebooks/module_02_eda.ipynb, figures/corr_heatmap.png, src/datefruit/, docs/, presentation/ |
| 2026-12-15 | Petr + Claude | New deadline (Jan 6) and reduced scope from the instructor's email recorded; own early timeline kept; talk outline for 4 methods proposed (D22 to D25) | docs/decisions.md, docs/requirements_checklist.md, docs/submission_checklist.md, docs/modules/README.md, README.md, presentation/outline.md, SKILL.md |
| 2026-12-15 | Petr + Claude | Deleted the removed modules 04b, 05a, 05b, 06, 07 with their functions, figures and two packages (D26) | notebooks/, docs/, figures/, src/datefruit/, scripts/run_all.sh, pyproject.toml, uv.lock, presentation/, team/README.md |
| 2026-12-15 | Sam + Codex | Module 02: restructure the EDA around predicting length, add width–length plots, pooled-fit residuals and width-adjusted colour correlations | notebooks/module_02_eda.ipynb, figures/length_by_width.png, src/datefruit/, docs/, presentation/ |
| 2026-12-15 | Petr + Claude | Module 01: removed LDA, QDA, factor analysis and clustering from the wording; Yeo-Johnson now justified by skew and extreme values; LDA check kept as a side note only | notebooks/module_01_data_cleaning.ipynb, docs/conclusions/module_01_conclusion.md, presentation/slide_cards/module_01.md, presentation/number_trace.csv |
| 2026-12-15 | Petr + Claude | Module 01: slide figure replaced by one skewness before/after chart (13 histograms kept in the notebook only); simpler chart proposals for Sam in team/sam/ | src/datefruit/plotting.py, notebooks/module_01_data_cleaning.ipynb, figures/skew_before_after.png, team/sam/ |
| 2026-12-15 | Petr + Claude | Module 03b: step 0 assumptions table (adds Dokol 3-variable normality, Box's M for Dokol and Safavi, covariance condition numbers) | src/datefruit/analysis.py, notebooks/module_03b_mean_vectors_manova.ipynb, figures/module_03b_assumptions.csv, docs/conclusions/module_03b_conclusion.md, presentation/ |
