# SkillCraft1 Master Table Dataset: description

Description of `SkillCraft1_Dataset.csv` in this folder. The CSV is the original file from UCI and is never edited.

Source: UCI Machine Learning Repository, dataset 272, http://archive.ics.uci.edu/dataset/272/skillcraft1+master+table+dataset (page read on Dec 3, 2026). The sections "Overview", "Dataset information" and "Variables" follow the UCI page. "Notes from the paper", "How each column was obtained", "Results of the paper" and "Corrections" are ours.

## Overview (UCI)

| Field | Value |
|---|---|
| Title | SkillCraft1 Master Table Dataset |
| Creators | Mark Blair, Joe Thompson, Andrew Henrey, Bill Chen |
| Donated | 21 Oct 2013 |
| Dataset characteristics | Multivariate |
| Subject area | Games |
| Associated tasks | Regression |
| Feature types | Integer, Real |
| Instances | 3,395 |
| Variables | 20 |
| Missing values | Yes (coded `?` in the CSV) |
| File | `SkillCraft1_Dataset.csv`, 488.5 KB |
| DOI | 10.24432/C5161N |
| License | Creative Commons Attribution 4.0 International (CC BY 4.0) |

## Dataset information (UCI)

- The data were used in Thompson et al. (2013), Video Game Telemetry as a Critical Tool in the Study of Complex Skill Learning. The list of possible game actions is discussed in that paper.
- Screen movements were aggregated into screen fixations with the dispersion-threshold algorithm of Salvucci and Goldberg (2000). Perception-action cycles (PACs) are fixations with at least one action.
- Time is recorded in timestamps of the StarCraft 2 replay file. At the "faster" game speed, 1 real-time second is roughly 88.5 timestamps.

## Variables (UCI "Additional Variable Information")

1. GameID: Unique ID number for each game (integer)
2. LeagueIndex: Bronze, Silver, Gold, Platinum, Diamond, Master, GrandMaster, and Professional leagues coded 1-8 (Ordinal)
3. Age: Age of each player (integer)
4. HoursPerWeek: Reported hours spent playing per week (integer)
5. TotalHours: Reported total hours spent playing (integer)
6. APM: Action per minute (continuous)
7. SelectByHotkeys: Number of unit or building selections made using hotkeys per timestamp (continuous)
8. AssignToHotkeys: Number of units or buildings assigned to hotkeys per timestamp (continuous)
9. UniqueHotkeys: Number of unique hotkeys used per timestamp (continuous)
10. MinimapAttacks: Number of attack actions on minimap per timestamp (continuous)
11. MinimapRightClicks: number of right-clicks on minimap per timestamp (continuous)
12. NumberOfPACs: Number of PACs per timestamp (continuous)
13. GapBetweenPACs: Mean duration in milliseconds between PACs (continuous)
14. ActionLatency: Mean latency from the onset of a PACs to their first action in milliseconds (continuous)
15. ActionsInPAC: Mean number of actions within each PAC (continuous)
16. TotalMapExplored: The number of 24x24 game coordinate grids viewed by the player per timestamp (continuous)
17. WorkersMade: Number of SCVs, drones, and probes trained per timestamp (continuous)
18. UniqueUnitsMade: Unique unites made per timestamp (continuous)
19. ComplexUnitsMade: Number of ghosts, infestors, and high templars trained per timestamp (continuous)
20. ComplexAbilitiesUsed: Abilities requiring specific targeting instructions used per timestamp (continuous)

The list is copied as written on the UCI page, typos included ("unites", "a PACs").

## Roles in this project

| Role | Variables |
|---|---|
| Identifier | GameID (kept only in `clean_raw.csv`) |
| Group | LeagueIndex; groups from `preprocessing.league_group`: Bronze, Silver, Gold, Platinum, Diamond, Master (1-6), GM-Pro (7-8) |
| Background (`config.BACKGROUND_VARS`) | Age, HoursPerWeek, TotalHours |
| Behaviour (`config.BEHAVIOUR_VARS`) | the other 15 variables, APM to ComplexAbilitiesUsed |

## Notes from the paper (Thompson et al. 2013)

- **Collection.** Players answered an online survey and uploaded one replay each, with age, hours played and a player ID. 9,222 began the survey and 5,917 were excluded. Reasons and counts as printed: no Battle.net ID (4,706), no valid replay (191), game shorter than 25,000 timestamps, about 5 minutes (72), not exactly two human players (44), speed slower than "faster" (5), no 1v1 ranking on Battle.net (141), not a ranked "Automatchup" game and not a GrandMaster game (356), fewer than 100 commands and screen movements (0), non-professional game on a version other than 1.3.6.19269 (no count printed), Battle.net ID not matching a player in the game (76), not 1v1 (0), GrandMaster league (35). The printed counts sum to 5,626, so 291 exclusions are not accounted for; the missing version count is the likely gap. 9,222 − 5,917 = 3,305 = the survey players in leagues 1-6.
- **Professional games (league 8, 55 games)** come from public replays of the GSL tournament (July-August 2011), downloaded from gaming websites. They did not go through the survey, so Age, HoursPerWeek and TotalHours are missing for all of them.
- **GrandMaster (league 7, 35 games)** was excluded from the paper because the group mixes casual and professional players. The paper therefore has 3,360 players in 7 leagues; this file has 3,395 rows in 8 leagues.
- **One game per player.** The paper states that each participant contributes a single game.
- **TotalHours** is described as hours of StarCraft 2 experience; StarCraft 1 experience was asked separately (mean 4.07 years). Materials S1 says only that players answered "a series of questions probing StarCraft experience, age, and country": the wording of the hours questions is not published, and neither source says that implausible hours were removed.
- **Context.** Survey games had to be played on StarCraft 2 version 1.3.6.19269. Neither the paper nor Materials S1 gives the survey date; the only dates are the professional games (July-August 2011) and the ethics study number 2011s0302. Survey players came from 77 countries, were aged 16-44 (median 21, mean 21.6) and almost all male (3,276 men, 29 women). The study is observational, and league is an ordinal skill measure.
- **Variable definitions (Materials S1).** The paper defines most behaviour variables per minute; this file has them per timestamp. UniqueHotkeys is "the number of keys used for assignment throughout the game" and UniqueUnitsMade the "number of different unit types ... produced in game". TotalMapExplored is defined as a count of unique grid locations "per minute", but the file has only whole numbers (5-58), as for the other two (0-10, 2-13). Games last 5 to 40 minutes, and game length is not in the file.
- League sizes in the paper match this file: 167, 347, 553, 811, 806, 621, (35 GrandMaster, excluded), 55.

## How each column was obtained (Materials S1)

Pipeline. Players filled in a survey on `www.skillcraft.ca` (StarCraft experience, age, country), gave a Battle.net ID and uploaded one replay of a recent game. The league was looked up on `www.sc2ranks.com` with the Battle.net ID. Replays were converted to text with the free tool SC2Gears (every action with its timestamp, a game summary and the chat log), loaded into a MySQL database, and the variables were computed with MATLAB scripts. Time: 88.5 timestamps = 1 second, estimated by the authors as the ratio of each game's last timestamp to the game length in the replay summary.

Terms used below:

- **Action.** Every command SC2Gears returns, except screen movements, leaving the game, an entry printed as "Seld" (meaning unclear) and 10 "Use ability" codes the authors could not identify (5f01, 6e00, 7b42, 12940, 14442, 15d09, 17200, 17801, 17901, 1fa0e). Hotkey selections are not actions for the PAC variables (paper).
- **Fixation (PoV).** Screen positions grouped with the fixation-IDT algorithm of Salvucci and Goldberg (2000): dispersion threshold 6 game coordinates, where dispersion = (max x − min x) + (max y − min y), and minimum duration 20 timestamps (about 230 ms). A **PAC** is a fixation with at least one action.
- **Off-screen.** A command to a point more than 20 game coordinates east or west of the screen centre, more than 15.5 north or more than 6 south. The authors assume such commands were given by clicking on the minimap.
- **Grid.** The map divided into squares of 24 × 24 game coordinates.

| Column | Source | How the value was obtained |
|---|---|---|
| GameID | Database | ID assigned by the researchers, no meaning. Runs from 52 to 10095 with gaps. |
| LeagueIndex | sc2ranks.com, or source of the replay | Leagues 1-7: looked up on sc2ranks.com with the Battle.net ID, which had to match a player in the replay. This is the league at the time of the survey, not necessarily at the time of the game. League 8: public GSL tournament replays (July-August 2011), not a ladder league. |
| Age | Survey | Self-reported. Question wording not published. |
| HoursPerWeek | Survey | Self-reported. Not mentioned in the paper, only in the UCI list. Question wording not published. |
| TotalHours | Survey | Self-reported hours of StarCraft 2 play. StarCraft 1 experience was asked separately and is not in the file. Not checked by the authors. |
| APM | Replay | Count of all actions per minute (see "Action" above). |
| SelectByHotkeys | Replay | Selections of a saved unit group with a number key, per timestamp. |
| AssignToHotkeys | Replay | Assignments of a unit group to a number key (0-9), per timestamp. |
| UniqueHotkeys | Replay | Number of keys 0-9 used for assignment in the game. Count per game, 0-10. |
| MinimapAttacks | Replay | Off-screen attack commands, per timestamp. |
| MinimapRightClicks | Replay | Off-screen right-click (contextual) commands, per timestamp. |
| NumberOfPACs | Replay, fixations | Number of PACs, per timestamp. |
| GapBetweenPACs | Replay, fixations | Mean time between PACs, in timestamps (S1 says milliseconds, see Corrections). |
| ActionLatency | Replay, fixations | Mean time from the start of a fixation to its first action, in timestamps (S1 says milliseconds). |
| ActionsInPAC | Replay, fixations | Mean number of actions per PAC; the smallest possible value is 1. |
| TotalMapExplored | Replay, fixations | Number of grid squares that contained at least one fixation. S1 says "per minute", but the file has whole numbers 5-58, so it is a count per game. |
| WorkersMade | Replay | Workers (SCV, Drone, Probe) trained, per timestamp. |
| UniqueUnitsMade | Replay | Number of different unit types produced. Count per game, 2-13. |
| ComplexUnitsMade | Replay | Ghosts, Infestors and High Templars trained, per timestamp. |
| ComplexAbilitiesUsed | Replay | Uses of abilities coded "complex" (aimed at a point or a unit), per timestamp. S1 codes 249 SC2Gears abilities; 21 are complex: 250mm Strike Cannons, Blink, Cancel Graviton Beam, Contaminate, Corruption, EMP Round, Feedback, Force Field, Fungal Growth, Graviton Beam, Infested Terran, Mass Recall, Neural Parasite, Psionic Storm, Seeker Missile, Sniper Round, Spawn Changeling, Tac Nuclear Strike, Transfusion, Vortex, Yamato Cannon. |

Not published: the wording of the survey questions, how the per-minute values in the paper became the per-timestamp values on UCI (most likely count / last timestamp), the SC2Gears version and its APM settings, and what the 10 excluded ability codes are. The paper has no data availability statement; the replays and survey answers were not published, and the UCI file is the only public data.

## Results of the paper (for comparison with ours)

- **Method.** Conditional inference random forests (R `party::cforest`, 1,000 trees, 5 variables per split), each run 25 times on a random 70% of the data. A variable counts as important if its median permutation importance is above the 95th percentile of a standard normal noise variable. GrandMaster is left out, and the Age and hours variables are not used.
- **Pairs of leagues two apart, not all leagues at once.** Accuracy against the majority-class baseline: Bronze-Gold 82.3% (77.8%), Silver-Platinum 78.3% (70.0%), Gold-Diamond 79.0% (59.3%), Platinum-Masters 80.7% (56.6%), Diamond-Professional 96.8% (93.6%), Bronze-Professional 98.6% (75.2%).
- **Main findings.** 12 of the 15 variables are important in at least one of the five pairs of leagues two apart, and 6 in all five. ActionLatency is one of the two strongest predictors in four of the five pairs, and the strongest in Gold-Diamond and Platinum-Masters. In Diamond-Professional, APM ranks above ActionLatency in all 25 runs, and AssignToHotkeys and SelectByHotkeys rank 2nd and 3rd. WorkersMade matters in the lower leagues but not the higher ones. ComplexAbilitiesUsed matters for Silver-Platinum and Gold-Diamond, ComplexUnitsMade for Silver-Platinum only. Rerunning with 125 players per league (professionals excluded) leaves the main findings "essentially unchanged".
- **Interpretation by the authors.** Which variables separate leagues changes with skill level, so a single comparison of novices and experts would miss it. A Bronze PAC lasts about 5 seconds, and a professional's about half that.

## Corrections and checks (ours)

- **GapBetweenPACs and ActionLatency are in timestamps, not milliseconds.** 1 timestamp is about 1000 / 88.5 = 11.3 ms. ActionLatency mean 63.74 × 11.3 = 720 ms, against 719.94 ms in the paper (Figure S1). GapBetweenPACs mean 40.36 × 11.3 = 456 ms, against 0.46 s in the paper (Figure S5). A 64 ms latency would also be faster than human reaction time.
- **Per-minute rates.** A rate per timestamp × 5,310 (88.5 × 60) is a rate per minute; APM is already per minute. The CSV means × 5,310 match the paper's per-minute means (Figures S3-S14): SelectByHotkeys 22.83 (paper 22.83), AssignToHotkeys 1.98 (1.99), MinimapAttacks 0.52 (0.52), MinimapRightClicks 2.06 (2.06), NumberOfPACs 18.39 (18.4), WorkersMade 5.48 (5.48), ComplexUnitsMade 0.32 (0.32), ComplexAbilitiesUsed 0.75 (0.75).
- **APM includes hotkey selections; the PAC variables do not.** Per game, APM / (ActionsInPAC × NumberOfPACs × 5,310 + SelectByHotkeys × 5,310) has median 0.99; without the SelectByHotkeys term the median is 1.14. APM and SelectByHotkeys therefore overlap by construction.
- **Duplicate.** GameID 4064 and 4075 are identical in all 19 other columns (both Diamond). The paper counts both; module 01 drops 4075.
- **Missing background values.** 168 values are missing (`?`): Age, HoursPerWeek and TotalHours for all 55 professional games, plus TotalHours for GameID 1064 and HoursPerWeek and TotalHours for GameID 5255 (both Diamond survey players). With the 10 implausible hours set to missing in module 01, this gives the 178 imputed values.
- **UniqueHotkeys contradicts AssignToHotkeys.** UniqueHotkeys is 0 in 189 games, but 183 of them have AssignToHotkeys > 0 (median 0.81 assignments per minute). By the Materials S1 definition (keys used for assignment) these games should have UniqueHotkeys ≥ 1. The zeros are mostly in leagues 1-4 (17, 34, 51, 50, 28, 3 games in leagues 1-6). The value 10 is also more frequent than 9 (110 against 51 games). The cause is not documented.
- **Hours that do not fit together.** 7 survey players report fewer total hours than hours per week (for example 28 per week and 3 in total; GameID 584, 2829, 3610, 5326, 6888, 7801, 8176), and 1 reports 0 hours per week with 365 in total (GameID 2985). These values are kept.
- **Rounded hours.** 63.5% of TotalHours values are multiples of 100 and 8.5% multiples of 1,000: the hours are rough self-estimates, not measurements.
- **GameID order.** Rows are sorted by GameID. Leagues 1-7 share IDs 52-9271; the 55 professional games have their own block, 10001-10095, so they were added separately.
- **Whole-game counts.** UniqueHotkeys, TotalMapExplored and UniqueUnitsMade are counts per game, not per timestamp as UCI writes (see Materials S1 above). They depend partly on game length, which is not in the file.
- **Implausible hours.** Module 01 sets HoursPerWeek above 100 (112, 140 and 168) and TotalHours above 8,760 (7 values: 9,000, 10,000, 10,260, 18,000, 20,000, 25,000 and 1,000,000) to missing and imputes them. 8,760 hours is one year of nonstop play. StarCraft 2 was released on 27 July 2010, about 13 months before the professional games, so these values need at least 22 hours of play a day; even if the survey ran until December 2011 they need about 17. The same 7 values are flagged by a robust rule on the log scale (median + 3.5 MAD = 7,047 hours). See the module 01 conclusion.

## References

- Blair M, Thompson J, Henrey A, Chen B (2013). SkillCraft1 Master Table Dataset. UCI Machine Learning Repository. doi:10.24432/C5161N
- Thompson JJ, Blair MR, Chen L, Henrey AJ (2013). Video Game Telemetry as a Critical Tool in the Study of Complex Skill Learning. PLoS ONE 8(9): e75129. doi:10.1371/journal.pone.0075129
- Thompson JJ, Blair MR, Chen L, Henrey AJ (2013). Materials S1: Supplemental Materials and Methods. PLoS ONE 8(9): e75129. doi:10.1371/journal.pone.0075129.s017
- Salvucci DD, Goldberg JH (2000). Identifying fixations and saccades in eye-tracking protocols. Proceedings of the 2000 Symposium on Eye Tracking Research & Applications (ETRA), 71-78. doi:10.1145/355017.355028
