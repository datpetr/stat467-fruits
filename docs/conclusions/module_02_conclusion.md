# Module 02 conclusion: Exploratory data analysis

Owner: Sam. Status: done, not yet reviewed.

## Objective
Describe the data and show what had to be fixed before testing.

## Input
`data/processed/clean_raw_no_imputation.csv`: 3,394 rows, `clean_raw.csv` with the 178 PMM values set back to missing (`cleaning_log_no_imputation.csv`). The EDA describes observed values only. The z-scores are computed in this module from that file by `analysis.no_imputation_z`: each of the 15 behaviour and 3 background variables is divided by its SD, Yeo-Johnson transformed and standardized, fitted on the observed values only; missing values stay missing. `clean_z.csv` is not used. Code: `analysis.no_imputation_z`, `analysis.variable_table`, `analysis.top_correlations`, `analysis.league_names`, `analysis.league_differences`, `plotting.plot_hist_before_after`, `plotting.plot_corr_heatmap`, `plotting.plot_violins_by_league`. Notebook: `notebooks/module_02_eda.ipynb`.

## Definitions
- Timestamp: the unit of game time in the replay, 1/88.5 s. A rate per timestamp × 5,310 is a rate per minute.
- PAC (Perception-Action Cycle): a screen fixation during which the player makes at least one action.
- Skewness: the third standardized moment. 0 is symmetric, positive means a long right tail.
- Excess kurtosis: the fourth standardized moment minus 3. 0 for a normal distribution, negative for a flat or two-part shape.
- Z-score: a value minus the mean, divided by the standard deviation; here computed after the Yeo-Johnson transform, so 0 is the average game and 1 is one SD above it on the transformed scale.
- Yeo-Johnson transform: a power transform with one parameter per variable, chosen to make the variable close to normal. It also works for zeros.
- Pearson $r$: the linear correlation of two variables, from -1 to 1.
- Fisher z interval: a confidence interval for $r$ computed on $\operatorname{arctanh}(r)$, whose standard error is $1/\sqrt{n-3}$.
- Kruskal-Wallis test: compares several groups using the ranks of the values; $H_0$: all groups have the same distribution.
- Mann-Whitney test: compares two groups using the ranks of the values; $U$ counts the pairs in which the first group has the larger value.
- Violin plot: a boxplot replaced by the estimated density of the values, drawn mirrored; the dashed lines are the quartiles.
- Epsilon squared $\varepsilon^2 = H/(n-1)$: the share of the variance of the ranks explained by the groups, from 0 to 1.

## Data dictionary
Full sources and corrections: `data/raw/README.md`.

| Variable | Role | Unit | Meaning |
|---|---|---|---|
| GameID | identifier | - | ID of the game, no meaning |
| LeagueIndex | group | 1-8 | Bronze, Silver, Gold, Platinum, Diamond, Master, GrandMaster, Professional |
| Age | background | years | self-reported age |
| HoursPerWeek | background | hours | self-reported hours of play per week |
| TotalHours | background | hours | self-reported total hours of StarCraft 2 play |
| APM | behaviour | per minute | actions per minute |
| SelectByHotkeys | behaviour | per timestamp | unit selections made with a hotkey |
| AssignToHotkeys | behaviour | per timestamp | units assigned to a hotkey |
| UniqueHotkeys | behaviour | count, 0-10 | number of different hotkeys used |
| MinimapAttacks | behaviour | per timestamp | attack commands given on the minimap |
| MinimapRightClicks | behaviour | per timestamp | right-clicks on the minimap |
| NumberOfPACs | behaviour | per timestamp | number of PACs |
| GapBetweenPACs | behaviour | timestamps | mean time between PACs |
| ActionLatency | behaviour | timestamps | mean time from the start of a PAC to its first action |
| ActionsInPAC | behaviour | actions | mean number of actions in a PAC |
| TotalMapExplored | behaviour | count | number of 24×24 map grid squares viewed |
| WorkersMade | behaviour | per timestamp | workers (SCV, Drone, Probe) trained |
| UniqueUnitsMade | behaviour | count | number of different unit types made |
| ComplexUnitsMade | behaviour | per timestamp | Ghosts, Infestors and High Templars trained |
| ComplexAbilitiesUsed | behaviour | per timestamp | abilities that need a target point or unit |

## Results

### Missing values (notebook section 2)
**Observation:** Only the background variables have missing values: Age 55 (1.62%), HoursPerWeek 59 (1.74%), TotalHours 64 (1.89%), 178 values in 67 rows. 55 of the 67 rows are league 8 (all professional games); the other 12 are 1 in league 3, 1 in 4, 5 in 5, 4 in 6 and 1 in 7. 3,327 rows are complete.

**Statistical evidence:** Rows with a missing value: league 8 = 55 of 55 (100%), leagues 1-7 = 12 of 3,339 (0.36%). Little's MCAR test (module 01): $\chi^2 = 620.4$, $df = 69$, $p = 1.25 \times 10^{-89}$.

**Conclusion:** Statistics that use a background variable describe leagues 1-7 only. In the league group GM-Pro they describe the 35 GrandMaster games, not the professionals.

### Variable table (notebook section 3)
**Observation:** 12 behaviour variables are continuous and 3 are integer counts (UniqueHotkeys 0-10, TotalMapExplored 5-58, UniqueUnitsMade 2-13). The background variables are whole numbers: Age 16-44, HoursPerWeek 0-98, TotalHours 3-6,000. Zeros: ComplexUnitsMade 67.21%, ComplexAbilitiesUsed 45.73%, MinimapAttacks 25.84%, UniqueHotkeys 5.57%, MinimapRightClicks 2.12%, SelectByHotkeys 0.47%, AssignToHotkeys 0.18%; the other behaviour variables have none.

**Statistical evidence:** Before the transform 11 of 15 behaviour variables have $|skew| > 1$; the largest are MinimapAttacks 4.83, ComplexAbilitiesUsed 3.78 and SelectByHotkeys 2.96. The background variables are also skewed: Age 1.15, HoursPerWeek 1.86, TotalHours 2.80. After Yeo-Johnson 0 of 18 have $|skew| > 1$; the largest are ComplexUnitsMade 0.86, ComplexAbilitiesUsed 0.52 and MinimapAttacks 0.34, all others are below 0.19.

**Conclusion:** The acceptance value is reproduced: 11 behaviour variables with $|skew| > 1$ before, 0 after. The three zero-inflated variables keep the largest skew after the transform.

### Histograms before and after the transform (`figures/hist_before_after.png`)
**Observation:** For each of the 18 variables, the raw histogram and the histogram after Yeo-Johnson and standardization, 40 bins. Raw: long right tails for the rate variables; TotalHours reaches 6,000 with most values below 1,000. After: APM, NumberOfPACs, GapBetweenPACs, ActionLatency, ActionsInPAC and WorkersMade are close to bell-shaped. MinimapAttacks, ComplexUnitsMade and ComplexAbilitiesUsed keep a single bar of zeros (877, 2,281 and 1,552 games) apart from the rest. The integer and background variables stay as separate bars, because a transform does not split tied values.

**Statistical evidence:** Excess kurtosis after the transform ranges from -1.35 (ComplexAbilitiesUsed) to 0.42 (ActionsInPAC). The lowest three are the zero-inflated variables (-1.35, -1.20, -1.17): a zero bar on the left and a flat part on the right.

**Conclusion:** 12 of 15 behaviour variables are close to normal one at a time. For MinimapAttacks, ComplexUnitsMade and ComplexAbilitiesUsed no power transform removes the zero spike, so results that assume normality are also reported without them (`config.ZERO_INFLATED_VARS`).

### Correlation heatmap (`figures/corr_heatmap.png`)
**Observation:** Pearson correlations of the 18 transformed variables (153 pairs), each pair on the rows where both values are observed. One block is strongly correlated: APM, SelectByHotkeys, AssignToHotkeys and NumberOfPACs are positive with each other and negative with GapBetweenPACs and ActionLatency. A second, weaker block is UniqueUnitsMade, ComplexUnitsMade, ComplexAbilitiesUsed and TotalMapExplored. TotalHours correlates with speed (APM 0.41, ActionLatency -0.37) and with HoursPerWeek (0.45). Age has no correlation above 0.21 in absolute value.

**Statistical evidence:** 14 of 153 pairs have $|r| > 0.5$ and 45 have $|r| > 0.3$. With $n \ge 3{,}327$ any $|r| > 0.034$ is significant at 0.05, so the size of $r$ matters, not the p-value. Pairs with a background variable use 3,327-3,339 rows; with the PMM values filled in (`clean_z.csv`) they differ by at most 0.022 (AssignToHotkeys and TotalHours).

**Conclusion:** Several behaviour variables measure the same thing (speed), so the correlation matrix is far from diagonal. This supports PCA and factor analysis (modules 04a, 04b) and warns of multicollinearity in regression and LDA.

### Top 6 correlations (notebook section 6)
**Observation:** NumberOfPACs and ActionLatency -0.872, APM and ActionLatency -0.825, APM and SelectByHotkeys 0.823, GapBetweenPACs and ActionLatency 0.686, APM and NumberOfPACs 0.683, APM and GapBetweenPACs -0.669. All six pairs are speed variables.

**Statistical evidence:** $n = 3{,}394$ for each pair. 95% Fisher z intervals: -0.880 to -0.864, -0.836 to -0.814, 0.811 to 0.833, 0.668 to 0.703, 0.664 to 0.700, -0.687 to -0.650. On the raw values APM and SelectByHotkeys is first ($r = 0.841$) and NumberOfPACs and ActionLatency second ($-0.820$): Pearson $r$ on skewed data depends on the tails.

**Conclusion:** The acceptance value is reproduced: the strongest correlation is NumberOfPACs and ActionLatency, $r = -0.87$. Players who act sooner after each screen fixation also complete more fixations with actions per unit of time.

### Differences between leagues (notebook section 7)
Shown twice. The 7 groups (GrandMaster and Pro merged) are the groups used by modules 03-06; they merge leagues 7 and 8 because both are below the minimum of 75 rows those methods need (`docs/analysis/assumptions_and_grouping.md`, section 6). Violin plots and Kruskal-Wallis do not estimate covariance matrices, so the EDA also shows the 8 leagues.

### Seven league groups (`figures/violins_by_league_group.png`)
**Observation:** `figures/violins_by_league_group.png`: raw values of APM, SelectByHotkeys, NumberOfPACs, ActionLatency, ActionsInPAC and TotalHours for the 7 league groups. The width of a violin is the estimated density, the dashed lines are the quartiles, and no violin extends beyond the observed values. Medians from Bronze to GM-Pro: APM 54.0 to 225.1, SelectByHotkeys 0.00067 to 0.01452 per timestamp (3.6 to 77.1 per minute), NumberOfPACs 0.00229 to 0.00521 per timestamp, ActionLatency 93.3 to 36.1 timestamps (1.05 to 0.41 s), TotalHours 200 to 1,175. APM, SelectByHotkeys, NumberOfPACs and ActionLatency change in the same direction at every step. ActionsInPAC rises from 4.16 (Bronze) to 4.88 (Silver) and then only to 5.33 (GM-Pro). SelectByHotkeys is packed near 0 up to Platinum with a long upper tail and spreads out from Diamond on. TotalHours for GM-Pro is the 34 GrandMaster games with a value.

**Statistical evidence:** Kruskal-Wallis test, $df = 6$, effect size $\varepsilon^2 = H/(n-1)$. ActionLatency $H = 1615.1$, $\varepsilon^2 = 0.476$; APM $H = 1570.0$, $\varepsilon^2 = 0.463$; NumberOfPACs $H = 1265.1$, $\varepsilon^2 = 0.373$; SelectByHotkeys $H = 1221.7$, $\varepsilon^2 = 0.360$; TotalHours $H = 832.3$, $\varepsilon^2 = 0.250$ ($n = 3{,}330$); ActionsInPAC $H = 117.7$, $\varepsilon^2 = 0.035$. For these six $p \le 4.9 \times 10^{-23}$; for APM and ActionLatency $p$ is too small to store and is shown as 0. The smallest effects over all 18 variables are Age ($\varepsilon^2 = 0.010$), UniqueUnitsMade (0.022), ActionsInPAC (0.035), ComplexUnitsMade (0.036) and ComplexAbilitiesUsed (0.037).

**Conclusion:** League is mostly a matter of speed: league group explains about 47% of the variance of the ranks of ActionLatency and of APM, while actions per fixation, unit choices and age explain less than 4%. The groups also differ in spread, a first sign that the covariance matrices are not equal (Box's M, module 03a).

### Eight leagues (`figures/violins_by_league.png`)
**Observation:** `figures/violins_by_league.png`: the same six variables for the 8 leagues, plus the merged GM-Pro group (orange, right of the dotted line; the same 90 games as GrandMaster and Pro together) for comparison. Medians for GrandMaster (35 games) and Pro (55 games): APM 185.3 and 274.3, SelectByHotkeys 0.00822 and 0.01982 per timestamp (43.6 and 105.2 per minute), NumberOfPACs 0.00495 and 0.00528, ActionLatency 39.7 and 35.4 timestamps, ActionsInPAC 5.31 and 5.59. The APM quartiles are 168.1-212.4 for GrandMaster and 222.2-313.3 for Pro, so the two boxes do not overlap. The merged GM-Pro violin is wider than either part: APM quartiles 188.8-288.9 (median 225.1), SelectByHotkeys 0.00825-0.02383. For NumberOfPACs, ActionLatency and ActionsInPAC the GM-Pro violin looks like its two parts, because they barely differ. The Pro panel of TotalHours is empty: the professionals have no survey values. Two variables are not monotone at the top: TotalMapExplored has median 28 for GrandMaster and 23 for Pro, and WorkersMade peaks in Master (0.00106) and falls to 0.00101 and 0.00095.

**Statistical evidence:** Kruskal-Wallis, $df = 7$ for the behaviour variables, $df = 6$ for the background variables (no Pro values). $\varepsilon^2$ is the same as with 7 groups to three decimals for the top variables (ActionLatency 0.476, APM 0.463, NumberOfPACs 0.373); the largest change is TotalMapExplored, 0.053 to 0.056. The 90 GrandMaster and Pro games are 2.7% of the rows, so splitting them barely changes a statistic computed on all 3,394.

**Conclusion:** Over all rows the merge costs almost nothing. Within the merged group it hides a real split, which section 7c tests.

### GrandMaster against Pro (notebook section 7c)
**Observation:** Mann-Whitney test of each behaviour variable, 35 GrandMaster against 55 Pro games. Pro is faster in APM (median 274.3 against 185.3), SelectByHotkeys (0.01982 against 0.00822), ActionLatency (35.4 against 39.7) and GapBetweenPACs (18.0 against 22.5). GrandMaster has the larger TotalMapExplored (28 against 23). NumberOfPACs (0.00495 against 0.00528), MinimapAttacks, WorkersMade and UniqueHotkeys do not differ.

**Statistical evidence:** With Bonferroni over 15 tests ($\alpha = 0.0033$), 5 differ: APM $U = 268$, $p = 9.2 \times 10^{-9}$; SelectByHotkeys $U = 264$, $p = 7.6 \times 10^{-9}$; ActionLatency $p = 7.1 \times 10^{-4}$; TotalMapExplored $p = 0.0015$; GapBetweenPACs $p = 0.0018$. Effect size: the probability that a random GrandMaster game has the larger value (ties count half), 0.5 meaning no difference: APM 0.14, SelectByHotkeys 0.14, ActionLatency 0.71, GapBetweenPACs 0.70, TotalMapExplored 0.70. NumberOfPACs 0.46 ($p = 0.47$).

**Conclusion:** GrandMaster and Pro differ mainly in how many actions they make (APM, hotkey selections), much less in how many fixations with actions they make (NumberOfPACs). Results for the merged GM-Pro group in later modules average over two groups with different APM levels.

## Module conclusion
The 15 behaviour variables are complete; the 178 missing background values sit in 67 rows, 55 of them the professional games. Yeo-Johnson brings the number of behaviour variables with $|skew| > 1$ from 11 to 0, but MinimapAttacks, ComplexUnitsMade and ComplexAbilitiesUsed keep a spike of zeros (25.84%, 67.21%, 45.73%). The speed variables form one strongly correlated block, led by NumberOfPACs and ActionLatency ($r = -0.872$). The same variables separate the leagues best (ActionLatency $\varepsilon^2 = 0.476$, APM $0.463$), while UniqueUnitsMade and Age barely differ between leagues ($\varepsilon^2 \le 0.022$). The merged GM-Pro group hides a split: Pro has a higher APM than GrandMaster (median 274.3 against 185.3, $p = 9.2 \times 10^{-9}$) but the same NumberOfPACs ($p = 0.47$).

## Limitations
- Background statistics exclude the professionals, so GM-Pro means GrandMaster for Age, HoursPerWeek and TotalHours.
- GrandMaster (35) and Pro (55) are small, so their violins rest on few games and the Mann-Whitney tests have little power.
- Correlations and Kruskal-Wallis tests are one or two variables at a time; normality of each variable does not imply multivariate normality (Mardia, module 03a).

## Likely oral questions
1. Why do MinimapAttacks, ComplexUnitsMade and ComplexAbilitiesUsed still look non-normal after the transform?
2. Why is the order of the top correlations different on the raw and the transformed values?
3. Why are GrandMaster and Pro merged in later modules, and what does the merge hide?
4. Why Kruskal-Wallis and not ANOVA for the league comparison, and what does $\varepsilon^2$ measure?
5. Why are the background statistics limited to leagues 1-7?

## References
- Thompson, J. J., Blair, M. R., Chen, L., Henrey, A. J. (2013). Video game telemetry as a critical tool in the study of complex skill learning. PLoS ONE 8(9): e75129.
- Yeo, I.-K., Johnson, R. A. (2000). A new family of power transformations to improve normality or symmetry. Biometrika 87(4), 954-959.
- Kruskal, W. H., Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis. JASA 47(260), 583-621.
- Mann, H. B., Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. Annals of Mathematical Statistics 18(1), 50-60.
- scikit-learn `PowerTransformer`, SciPy `scipy.stats.kruskal` and `mannwhitneyu`, seaborn `violinplot`.
