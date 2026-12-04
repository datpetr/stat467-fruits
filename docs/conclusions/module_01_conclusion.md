# Module 01 conclusion: Data cleaning

Owner: Petr. Status: done, files written to `data/processed/`. Not yet committed.

## Objective
One trusted dataset that every other module reads.

## Pipeline in order
Each step is in the notebook (`module_01_data_cleaning.ipynb`) and in `build_clean_datasets()` in `src/skillcraft/preprocessing.py`. The sections below give the evidence for each decision.

| # | Step (notebook) | What we did | Why | Result |
|---|---|---|---|---|
| 0 | Load (step 0) | Read the raw CSV with `?` as missing. | The file codes missing values as `?`. | 3,395 rows, 20 columns. Age, HoursPerWeek and TotalHours have 55, 56 and 57 missing; the 15 behaviour variables have none. |
| 1 | Check the missing values (step 1) | Counted missing values per column, ran Little's MCAR test and a sensitivity run on the first canonical correlation. | The choice of imputation depends on whether the values are missing at random. | MCAR rejected ($\chi^2 = 620.4$, $df = 69$, $p = 1.25 \times 10^{-89}$). All 55 league 8 rows are missing the background values. Shifting imputed values by $\pm 1$ SD moves $r_1$ by at most 0.023. |
| 2 | Drop the duplicate game (step 2) | Dropped GameID 4075, kept 4064. | The two rows are identical in all 19 other columns, so they are one game entered twice and would count double. | 3,394 rows. |
| 3 | Check the other 8 flagged games (step 3) | Compared them with their league (|z|) and with all games (Mahalanobis $D^2$). Kept all 8. | The pilot list gave no reason. None of them is an outlier: $D^2$ 9.2 to 24.8 against a cutoff of 37.7. | 8 games kept. The pilot spec dropped all 10, so it has 3,385 rows. |
| 4 | Set impossible values to missing (step 2) | HoursPerWeek above 100 and TotalHours above 8,760 are set to missing. The HoursPerWeek limit comes from the gap in the sorted values; the TotalHours limit is one year of 24/7 play. | 168, 140 and 112 hours a week are more than a person can play. The data were collected about 13 months after StarCraft 2 was released, so more than 8,760 hours means at least 22 hours a day since release. The rest of those rows is normal, so the rows stay. | 10 values: HoursPerWeek of 2000, 3733, 4817; TotalHours of 72, 2246, 5140, 5610, 6020, 6242, 6518. |
| 5 | Impute with PMM (step 2) | Filled the 67 rows with a missing background value by predictive mean matching (5 donors, `config.SEED`). Added the flag `background_imputed`. | MCAR is rejected, so deleting rows or using the mean would be biased. PMM copies real values. The sensitivity run supports working under MAR. | 67 rows filled (55 league 8, 5 league 5, 4 league 6, 1 each in leagues 3, 4 and 7). |
| 6 | League groups (step 4) | Defined seven groups in `config.LEAGUE_GROUP_BINS`: leagues 1-6 alone, 7 and 8 merged. `league_group()` computes them from `LeagueIndex`; they are not a column in the files. | Leagues 7 and 8 have only 35 and 55 rows. Among groupings of neighbouring leagues with every group at least 75 rows, AIC picks this one and no BIC choice is stable. | 167 / 347 / 553 / 811 / 805 / 621 / 90 rows. |
| 7 | Check the missing values again (step 5) | Counted missing values in the 18 analysis variables. | To confirm the table is complete. | 0 missing. |
| 8 | Transform the behaviour variables (steps 6, 7) | Divided each variable by its SD, applied Yeo-Johnson, standardized. | 11 of 15 variables had $\|skew\| > 1$ and some had heavy tails. Many methods assume near-normal data. Box-Cox cannot be used because several variables contain zeros. The SD division keeps the fitted powers in a sensible range. | 0 of 15 have $\|skew\| > 1$; excess kurtosis is at most 0.42. |
| 9 | Check the zero-inflated variables (step 7b) | For MinimapAttacks, ComplexUnitsMade and ComplexAbilitiesUsed built a zero flag and a Yeo-Johnson of the positive part, and compared models with and without them. Not written to the files. | 26%, 67% and 46% of their values are exactly 0, and no power transform spreads identical values. | Positive parts are closer to normal ($W$ 0.95, 0.99, 0.97), but the flags add no league information (LR $p = 0.28$, AIC and BIC worse). |
| 10 | Standardize the background variables (step 7c) | Applied the same recipe to Age, HoursPerWeek and TotalHours, with the PMM values included. | Module 07 compares them with the behaviour variables, so they need one scale. TotalHours has skew 2.92 and must be transformed before it is scaled. | Skew after: 0.04, 0.04, 0.02. |
| 11 | Write the files (step 8) | Wrote `clean_raw.csv`, `clean_z.csv` and `cleaning_log.csv`. | Every module reads the same data and does not clean it again. GameID is only an identifier, so it stays only in `clean_raw.csv`. Columns that can be computed from others are not stored. | 3,394×21, 3,394×19 and 11 log rows. |

## Definitions
- MCAR (missing completely at random): the chance that a value is missing does not depend on any variable.
- MAR (missing at random): the chance that a value is missing depends only on other observed variables.
- MNAR (missing not at random): the chance that a value is missing depends on the missing value itself.
- Little's MCAR test: compares the mean of the rows in each missing pattern with the overall mean estimated by EM, and rejects MCAR when they differ more than chance allows.
- EM algorithm: an iterative method that estimates the mean and covariance when some values are missing.
- Predictive mean matching (PMM): fills a missing value with the real value of one of the 5 observed rows whose regression prediction is closest.
- Sensitivity analysis: repeats an analysis under different assumptions about the missing values, here by shifting the imputed values by delta standard deviations.
- First canonical correlation $r_1$: the largest correlation between a linear combination of the behaviour variables and one of the background variables.
- Skewness: the third standardized moment. 0 is symmetric, positive means a long right tail.
- Yeo-Johnson transform: a power transform with one parameter $\lambda$ per variable, chosen to make the variable close to normal. It also works for zeros.

## Results

### Missing values in the raw file (notebook step 1)
**Observation:** 3,395 rows. Age has 55 missing values (1.62%), HoursPerWeek 56 (1.65%) and TotalHours 57 (1.68%). The 15 behaviour variables have none. Missing values occur in 57 rows: all 55 league 8 rows (55 of 55) and 2 league 5 rows (2 of 806). Leagues 1-4, 6 and 7 have none.

**Statistical evidence:** Share of rows with a missing background value: league 8 = 100%, leagues 1-7 = 2 of 3,340 (0.06%).

**Conclusion:** Missingness is concentrated in league 8. Age, HoursPerWeek and TotalHours cannot be treated as randomly missing.

### Little's MCAR test (notebook step 1)
**Observation:** Run on the 3,394 rows after dropping 4075 and setting 10 impossible values to missing. 19 variables: the 15 behaviour variables after Yeo-Johnson, LeagueIndex, Age, HoursPerWeek and log1p(TotalHours). 5 missing patterns: 3,327 complete rows, 55 rows missing all three background variables, 8 rows missing TotalHours only, 3 rows missing HoursPerWeek only, 1 row missing HoursPerWeek and TotalHours. All 55 league 8 rows are missing, against 12 of 3,339 rows in leagues 1-7.

**Statistical evidence:** $\chi^2 = 620.4$, $df = 69$, $p = 1.25 \times 10^{-89}$. $H_0$: the data are MCAR. Little's test has no effect size; the league 8 share (100% against 0.36%) shows the size of the departure.

**Conclusion:** $H_0$ is rejected at $\alpha = 0.05$. Missingness depends on league, so these three variables are used only in module 07.

### Why the values are missing
**Observation:** Thompson et al. (2013) report that survey respondents supplied a replay, demographics and a player ID, and that the professional replays "were obtained from gaming websites", 55 games from the GSL tournament. The dataset has 55 league 8 rows.

**Statistical evidence:** None. The paper does not state that professionals have no Age, HoursPerWeek or TotalHours. The link is our reading of how their replays were collected. The UCI page gives no reason for the missing values.

**Conclusion:** The missingness is most likely structural, caused by the data source, and not by the value of the missing variables. Imputing league 8 would be an extrapolation from other leagues.

### Sensitivity of the first canonical correlation to the missing values (notebook step 1)
**Observation:** The 67 rows with a missing background value (55 league 8, 5 league 5, 4 league 6, 1 each in leagues 3, 4 and 7) were imputed by PMM (5 donors, 20 draws, seed `config.SEED`). Imputed values were then shifted by $\delta \in \{-1, -0.5, 0, 0.5, 1\}$ standard deviations to simulate MNAR. The CCA is between the 15 behaviour variables and the background variables (Age, HoursPerWeek, log1p(TotalHours)). For leagues 1-7, $r_1$ is 0.486, 0.487, 0.488, 0.489 and 0.489. For all leagues, $r_1$ is 0.486, 0.492, 0.498, 0.503 and 0.509.

**Statistical evidence:** Draw-to-draw SD of $r_1$ is 0.002-0.003 (all leagues) and 0.000 (leagues 1-7). The range over $\delta$ is 0.023 (all leagues) and 0.003 (leagues 1-7). Complete cases (n = 3,327) give $r_1 = 0.487$.

**Conclusion:** The MAR or MNAR assumption does not change $r_1$ within $\pm 1$ SD. Module 07 keeps leagues 1-7, so its result does not depend on the assumption.

## Decision: duplicate games
GameID 4064 and 4075 have identical values in all 19 other columns, so they are one game entered twice. 4064 is kept and 4075 is dropped.

## Decision: the other 8 flagged games
The pilot run also flagged 1172, 2183, 2652, 5247, 7011, 7988, 8236 and 8750. Their largest within-league |z| is 1.51 to 3.21 (maximum over all rows: 15.2). Their Mahalanobis distance $D^2$ (distance from the centre of the 15 behaviour variables, counting correlations) is 9.2 to 24.8, ranks 225 to 2,874 of 3,395, and is below the cutoff of 37.7 ($\chi^2$ at $p = 0.999$, 15 degrees of freedom). 47 other rows are above the cutoff, for example GameID 6550 ($D^2 = 111.8$). The data give no reason to drop the 8 games, so they stay, and the source of the pilot list is not documented. `config.DROP_GAME_IDS` = [4075], so the cleaned data have 3,394 rows. The pilot run had 3,385 rows because it dropped all 10.

## Decision: impossible values
HoursPerWeek: sorted values rise to 98 and then jump to 112, 140 and 168. The limit is 100 (`config.MAX_HOURS_PER_WEEK`), inside this gap. 168 hours is the whole week.

TotalHours: Thompson et al. (2013) report participants' "hours of Starcraft 2 experience" from the survey; we read TotalHours as that answer (the variable definitions are in their supplementary Materials S1, which we did not read). Their games were played on version 1.3.6, and the professional games are from July and August 2011. StarCraft 2 was released on 27 July 2010, so a player could have had about 13 months, or roughly 9,600 hours, of play. The limit is 8,760 hours, one year of 24/7 play (`config.MAX_TOTAL_HOURS`). The 7 values above it are 1,000,000 (GameID 5140), 25,000 (6518), 20,000 (2246), 18,000 (5610), 10,260 (6242), 10,000 (72) and 9,000 (6020). Each needs at least 22 hours a day since release; all but 9,000 are more than the roughly 9,600 hours since release. They also contradict the same players' HoursPerWeek (8 to 42). The next value, 6,000, is about 15 hours a day since release and stays. An earlier version of this module used 50,000 from the gap in the sorted values; it kept the six values from 9,000 to 25,000.

The 10 values are set to missing and filled by PMM. The rows stay, because their behaviour variables are normal.

## Decision: impute with PMM
1. Little's test rejects MCAR ($p = 1.25 \times 10^{-89}$), so dropping the 67 rows or filling with a mean would be biased.
2. League 8 is missing in full, so no method can check the values. The source reading (Thompson et al. 2013) points to the data source as the cause, not to the values.
3. The sensitivity run shifts the PMM values by up to $\pm 1$ SD. $r_1$ changes by at most 0.023, so we work under MAR and do not model MNAR.
4. `impute_background_pmm` fills the 67 rows once with `config.SEED` and writes them to `clean_raw.csv` with a flag column `background_imputed`. Module 07 uses leagues 1-7 and filters on the flag.

## Decision: seven league groups
`config.LEAGUE_GROUP_BINS` = [0, 1, 2, 3, 4, 5, 6, 8] gives Bronze 167, Silver 347, Gold 553, Platinum 811, Diamond 805, Master 621 and GM-Pro 90 rows. Only GrandMaster (35) and Pro (55) are merged. `preprocessing.league_group(LeagueIndex)` gives the labels; they are not stored, because they follow from `LeagueIndex`.

The rule was fixed before the run: only neighbouring leagues, every group at least 75 rows (5 times the 15 variables), a normal model with one mean per group and a common covariance, the grouping chosen by BIC and AIC, and the BIC choice must win at least 50% of 200 bootstrap resamples; otherwise the simpler grouping is taken. On the 13 `config.LEAGUE_VARS`, AIC picks these seven groups. BIC picks the same with Bronze and Silver merged, but only in 98 of 200 resamples (seven groups: 84), so it fails the stability rule and the seven groups are kept. Every pair of neighbouring leagues differs (Hotelling $T^2$ with separate covariances, $p \le 5 \times 10^{-15}$; Mahalanobis $D$ 0.71 to 2.30). The earlier four groups (1-2, 3-4, 5-6, 7-8) kept 77.5% of the between-league separation and were rejected against 8 leagues (Wilks $\Lambda = 0.833$, $p = 8.5 \times 10^{-94}$). Details: `docs/analysis/assumptions_and_grouping.md`.

## Decision: variables for league tasks
`config.LEAGUE_VARS` holds 13 of the 15 behaviour variables; MinimapRightClicks and ComplexUnitsMade are left out. The choice compares models for the ordered `LeagueIndex` (ordinal logit):

| Variables | LR test against all 15 | AIC | BIC | LDA accuracy, 10x10 CV |
|---|---|---|---|---|
| all 15 | - | 9125.9 | 9260.7 | 39.5% |
| 13 (`LEAGUE_VARS`) | $\chi^2 = 0.4$, $df = 2$, $p = 0.82$ | 9122.3 | 9244.9 | 39.8% |
| 11 (also without TotalMapExplored, UniqueUnitsMade) | $\chi^2 = 25.8$, $df = 4$, $p = 3.5 \times 10^{-5}$ | 9143.7 | 9254.0 | 39.7% |

The 13 lose nothing against the 15 and improve both AIC and BIC. The 11, chosen first by filter, wrapper and embedded methods that treat leagues as unordered, lose information: TotalMapExplored carries ordered league information (LR $p = 0.002$ when dropped alone). APM stays although the other 14 explain 96.8% of it: dropping it loses information (LR $\chi^2 = 24.6$, $p = 7 \times 10^{-7}$). No accuracy difference is significant (corrected repeated-CV $t$-test, $p \ge 0.25$). The two dropped variables stay in `clean_z.csv` and in `BEHAVIOUR_VARS` for PCA, factor analysis and clustering. Hypothesis tests on league (MANOVA, $T^2$) use all 15, so the variables are not chosen and tested on the same question.

## Result: missing values after cleaning
Age, HoursPerWeek, TotalHours had 55, 59 and 64 missing values after the impossible values were set to missing, and the 15 behaviour variables had none. After PMM all 18 variables are complete. 67 rows are flagged in `background_imputed`.

## Decision: skewness and the Yeo-Johnson transform
11 of the 15 behaviour variables have $|skew| > 1$ before (largest: MinimapAttacks 4.83, ComplexAbilitiesUsed 3.78, SelectByHotkeys 2.96). Each variable is divided by its SD, transformed with Yeo-Johnson and standardized (`yeo_johnson_standardize`). The division is needed: on the raw scale several variables are near 0.0001 and scikit-learn's optimizer returned $\lambda$ down to -13,007. With the division $\lambda$ runs from -2.65 (ComplexUnitsMade) to 0.73 (UniqueHotkeys). Afterwards 0 of 15 have $|skew| > 1$; the largest is ComplexUnitsMade at 0.86 (its median is 0). Means are 0 and SDs 1. The z-scores correlate at least 0.985 with those of the unscaled transform.

## Transformation applied to each variable
Every behaviour variable gets the same recipe: divide by its SD, apply Yeo-Johnson with $\lambda$ chosen by maximum likelihood, then standardize to mean 0 and SD 1. $\lambda$ below 0 pulls in a long right tail, $\lambda$ near 1 changes little. For the three zero-inflated variables the check in step 7b also applied the recipe to the positive values alone (own $\lambda$); that version is not written. Skew after and $W$ after are for the positive part for these three, and for the written column for the others.

| Variable | Zeros | Transformation | Skew before | $\lambda$ | Skew after | $W$ after | Why |
|---|---|---|---|---|---|---|---|
| APM | 0% | SD scaling, Yeo-Johnson, standardize | 1.20 | -0.33 | 0.01 | 0.999 | right skew, no zeros |
| SelectByHotkeys | 0% | same | 2.96 | -1.43 | 0.19 | 0.980 | strong right skew; Yeo-Johnson beats log1p ($W$ 0.929) |
| AssignToHotkeys | 0% | same | 1.14 | 0.05 | -0.00 | 0.993 | $\lambda$ near 0 is a log; square root ties (0.995) |
| UniqueHotkeys | 6% | same | 0.21 | 0.73 | -0.04 | 0.973 | nearly symmetric integer count; transform changes little |
| MinimapAttacks | 26% | same; positive part checked | 4.83 | -1.76 | 0.27 | 0.952 | zero spike; $\lambda$ for the positive part = -1.61 |
| MinimapRightClicks | 2% | same | 2.56 | -0.79 | 0.08 | 0.988 | strong right skew, few zeros |
| NumberOfPACs | 0% | same | 0.55 | 0.25 | 0.00 | 0.999 | mild skew |
| GapBetweenPACs | 0% | same | 1.91 | -0.52 | -0.01 | 1.000 | skew and heavy tail (excess kurtosis 9.3 before, 0.16 after) |
| ActionLatency | 0% | same | 1.15 | -0.47 | -0.00 | 0.999 | right skew |
| ActionsInPAC | 0% | same | 1.60 | -0.49 | -0.02 | 0.997 | skew and heavy tail (7.3 before, 0.42 after) |
| TotalMapExplored | 0% | same | 0.63 | 0.18 | -0.00 | 0.997 | mild skew; integer steps stay |
| WorkersMade | 0% | same | 1.66 | -0.61 | 0.01 | 0.999 | right skew |
| UniqueUnitsMade | 0% | same | 0.19 | 0.69 | -0.01 | 0.973 | nearly symmetric integer count; transform changes little |
| ComplexUnitsMade | 67% | same; positive part checked | 2.30 | -2.65 | 0.02 | 0.993 | zero spike; $\lambda$ for the positive part = -0.30 |
| ComplexAbilitiesUsed | 46% | same; positive part checked | 3.78 | -2.11 | 0.18 | 0.968 | zero spike; $\lambda$ for the positive part = -1.24 |
| Age (`Age_z`) | 0% | same | 1.15 | -1.56 | 0.04 | n/a | right skew; PMM values included |
| HoursPerWeek (`HoursPerWeek_z`) | 0% | same | 1.84 | -0.61 | 0.04 | n/a | right skew; PMM values included |
| TotalHours (`TotalHours_z`) | 0% | same | 2.92 | -0.59 | 0.02 | n/a | heavy tail (excess kurtosis 15.19 before, -0.29 after); PMM values included |

For the three zero-inflated variables the first $\lambda$ is from the whole column, which is the one written (it still has the spike); the $\lambda$ in the "Why" cell is for the positive part in the check.

## What is standardized
- Standardized to mean 0 and SD 1 in `clean_z.csv`: the 15 behaviour z-columns and the 3 background columns `Age_z`, `HoursPerWeek_z`, `TotalHours_z` (over all 3,394 rows, with the 67 PMM-filled rows included).
- Not standardized: LeagueIndex (the target).
- GameID is an identifier, not an analysis variable. It is only in `clean_raw.csv`, which has the same rows in the same order as `clean_z.csv`.
- `clean_raw.csv` holds every variable in its original units. Only `clean_z.csv` holds transformed values.
- The background variables are standardized because module 07 compares them with the behaviour variables on one scale. Canonical correlations do not change under scaling, but loadings and coefficients become comparable. TotalHours had to be transformed first: its skew is 2.92 after cleaning.

## Decision: zero-inflated variables
After Yeo-Johnson, MinimapAttacks (877 zeros, 26%), ComplexUnitsMade (2,281, 67%) and ComplexAbilitiesUsed (1,552, 46%) still show a spike at one value: their Q-Q plots have a flat shelf and a jump, with excess kurtosis -1.20, -1.17 and -1.35 and Shapiro-Wilk $W$ of 0.91, 0.64 and 0.80. Identical values cannot be spread by a power transform. Rank-based normal scores (`QuantileTransformer`) do not fix them either. For each of the three, `split_zero_inflated` builds a flag `<var>_is_zero` and a standardized Yeo-Johnson of the positive part `<var>_pos_z` (NaN where the value is 0). The positive parts have $W$ of 0.95, 0.99 and 0.97 and excess kurtosis -1.09, -0.59 and -0.98: light-tailed, not heavy-tailed. These columns are not written. In an ordinal logit of `LeagueIndex`, adding the 3 flags to the 15 z-scores gives LR $\chi^2 = 3.8$, $df = 3$, $p = 0.28$, with AIC 9125.9 to 9128.1 and BIC 9260.7 to 9281.3; using the flags and positive parts instead of the z-scores gives AIC 9133.9 and BIC 9287.1, and LDA accuracy changes by -0.1 points ($p = 0.81$). `_pos_z` is also missing for every zero, so PCA, LDA, MANOVA and CCA could not use it. The other 12 variables keep one Yeo-Johnson transform; no other transform (square root, log1p, Box-Cox) was better for any of them by more than 0.002 in $W$. After the transform no column has excess kurtosis above 0.42, so no heavy tails remain. Shapiro-Wilk $p$-values are not used as a decision rule: with n = 3,394 they reject for small departures, and the integer counts (UniqueHotkeys, UniqueUnitsMade, TotalMapExplored) always reject because of ties.

## Files written
`build_clean_datasets()` writes `clean_raw.csv` (3,394 rows, 21 columns: GameID, LeagueIndex, the 18 variables in original units, `background_imputed`), `clean_z.csv` (3,394 rows, 19 columns: LeagueIndex, the 15 z-scores and `Age_z`, `HoursPerWeek_z`, `TotalHours_z`; no missing values) and `cleaning_log.csv` (11 rows: drop 4075; set to missing HoursPerWeek of 2000, 3733, 4817 and TotalHours of 72, 2246, 5140, 5610, 6020, 6242, 6518). The pilot spec had 3,385 rows because it dropped all 10 flagged games; here 3,394.

## Module conclusion
The raw file has 3,395 rows and missing values only in Age, HoursPerWeek and TotalHours (55, 56 and 57). After dropping the duplicate 4075 and setting 10 impossible values to missing (3 HoursPerWeek above 100, 7 TotalHours above 8,760), 3,394 rows remain, 67 with a missing value (55 in league 8). Little's test rejects MCAR ($\chi^2 = 620.4$, $df = 69$, $p = 1.25 \times 10^{-89}$). The 67 rows are filled by PMM under MAR and marked in `background_imputed`. Including league 8 changes $r_1$ by at most 0.023 across $\pm 1$ SD. The 15 behaviour variables are Yeo-Johnson transformed (11 skewed before, 0 after, no heavy tails); a zero flag and positive part for the 3 zero-inflated ones add no league information and are not kept. The seven league groups are 167 / 347 / 553 / 811 / 805 / 621 / 90 (only GrandMaster and Pro merged). League tasks use 13 of the 15 variables (`config.LEAGUE_VARS`), which lose nothing against all 15 (LR $p = 0.82$). Age, HoursPerWeek and TotalHours are standardized the same way (skew 1.15, 1.84, 2.92 before; 0.04, 0.04, 0.02 after). The three files in `data/processed/` hold the result: `clean_raw.csv` in original units with GameID and the imputation flag, `clean_z.csv` with 19 columns, and `cleaning_log.csv` with every dropped or blanked value.

## Limitations
- Results for Age, HoursPerWeek and TotalHours apply to leagues 1-7. No conclusion is drawn for league 8.
- The PMM values for league 8 are borrowed from leagues 5-7, so they cannot be larger or smaller than those donors. Shifts above 1 SD and the CCA loadings were not tested.
- The MAR assumption is supported only by the sensitivity run. It cannot be tested, because league 8 has no observed values.
- The cause of the missingness is our reading of Thompson et al. (2013), not a statement in the paper.
- MinimapAttacks, ComplexUnitsMade and ComplexAbilitiesUsed are not normal after the transform (zero spike). Methods that assume normality (modules 03 and 05) should report results with and without these three variables.
- The scaling by the SD before Yeo-Johnson is a choice: the transform is not unit-free. Dividing by the median of the positive values or by the maximum gave nearly the same skew and Kolmogorov-Smirnov distance.
- Two flat-topped positive parts (MinimapAttacks, ComplexAbilitiesUsed) and the integer counts stay non-normal.
- The powers and the standardization are fitted on all 3,394 rows, with no train/test split, so a little information from test rows reaches the transform in module 05. The powers are not saved to a file, so new data cannot be transformed the same way.
- The 100 hours a week limit comes from a gap in the sorted values of this file. The 8,760 total hours limit rests on the release date and the game version in Thompson et al. (2013); the paper gives no exact collection date. Values just below it (6,000, about 15 hours a day since release) are kept but are extreme.

## Likely oral questions
1. Why impute with PMM and not drop the rows? Dropping league 8 loses 55 of the 90 GM-Pro rows, and PMM copies real values, so none are invented. The flag `background_imputed` marks them.
2. What does Little's test compare, and why is it run on all variables together? Missing patterns against the EM mean; one pattern alone does not say whether missingness depends on the data.
3. How can you say MAR against MNAR does not matter? Shifting imputed values by up to 1 SD moves $r_1$ by at most 0.023 (0.003 for leagues 1-7). This is a robustness check, not a proof for larger shifts.
4. Why Yeo-Johnson and not Box-Cox or a log? Box-Cox needs strictly positive values and several variables contain zeros. Square root and log1p left more skew and kurtosis (for example GapBetweenPACs: excess kurtosis 1.97 with the square root and 1.28 with log1p of the value divided by its median, against 0.16 with Yeo-Johnson).
5. Why divide by the SD first? Yeo-Johnson is not unit-free for values above 0, and without the division some powers reached -13,007. Dividing by the median or the maximum gave nearly the same result, so it is a convenience, not a rule.
6. Why no zero flag for the three zero-inflated variables? 26%, 67% and 46% of their values are exactly 0, so a flag and a positive part were tested. They add no league information (LR $p = 0.28$, AIC and BIC worse), and the positive part is missing for every zero, so multivariate methods could not use it.
7. Why did you keep 8 of the 10 pilot-flagged games? Their within-league |z| (1.51 to 3.21) and $D^2$ (9.2 to 24.8, cutoff 37.7) show no outlier, and the source of the list is not documented. Only 4075 is a proven duplicate.
8. Where do the limits of 100 hours a week and 8,760 hours come from? HoursPerWeek: the gap in the sorted values (98, then 112, 140, 168). TotalHours: StarCraft 2 had been out for about 13 months when the data were collected (version 1.3.6, professional games from July and August 2011), so 8,760 hours (one year of 24/7 play) is a generous upper bound. The 7 values above it need at least 22 hours a day since release.
9. Why is GameID not in `clean_z.csv`? It is an identifier, not a variable, and could carry hidden order information. It stays in `clean_raw.csv` for tracing, and both files have the same row order.
10. Why seven league groups and not four? With a size rule of 75 rows fixed in advance, AIC merges only GrandMaster and Pro, and BIC's extra merge of Bronze and Silver is not stable (98 of 200 resamples). Four groups lose 22.5% of the separation, and every pair of neighbouring leagues differs.
11. Why leave 2 variables out of league tasks but keep them in the file? Dropping MinimapRightClicks and ComplexUnitsMade loses nothing (LR $p = 0.82$) and improves AIC and BIC; they stay for PCA and clustering, which describe behaviour rather than league.
12. Why not store the league groups as a column? They are a fixed function of `LeagueIndex`; storing both invites using the wrong one. `league_group()` gives them in one line.

## References
- Thompson JJ, Blair MR, Chen L, Henrey AJ (2013). Video Game Telemetry as a Critical Tool in the Study of Complex Skill Learning. PLoS ONE 8(9): e75129. doi:10.1371/journal.pone.0075129
- Little RJA (1988). A test of missing completely at random for multivariate data with missing values. Journal of the American Statistical Association 83(404): 1198-1202. doi:10.1080/01621459.1988.10478722
- van Buuren S (2018). Flexible Imputation of Missing Data, 2nd ed. Chapman & Hall/CRC.
