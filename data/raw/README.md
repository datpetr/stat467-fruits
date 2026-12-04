# SkillCraft1 Master Table Dataset: description

Description of `SkillCraft1_Dataset.csv` in this folder. The CSV is the original file from UCI and is never edited.

Source: UCI Machine Learning Repository, dataset 272, http://archive.ics.uci.edu/dataset/272/skillcraft1+master+table+dataset (page read on Dec 3, 2026). The sections "Overview", "Dataset information" and "Variables" follow the UCI page. "Notes from the paper" and "Corrections" are ours.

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

- **Collection.** Players answered an online survey and uploaded one replay each, with age, hours played and a player ID. 9,222 began the survey and 5,917 were excluded, mainly for a missing Battle.net ID (4,706), no valid replay (191) or a non-ladder game (356). Games shorter than 25,000 timestamps (about 5 minutes) or played slower than "faster" speed were also excluded.
- **Professional games (league 8, 55 games)** come from public replays of the GSL tournament (July-August 2011), downloaded from gaming websites. They did not go through the survey, so Age, HoursPerWeek and TotalHours are missing for all of them.
- **GrandMaster (league 7, 35 games)** was excluded from the paper because the group mixes casual and professional players. The paper therefore has 3,360 players in 7 leagues; this file has 3,395 rows in 8 leagues.
- **One game per player.** The paper states that each participant contributes a single game.
- **TotalHours** is described as hours of StarCraft 2 experience; StarCraft 1 experience was asked separately (mean 4.07 years). Materials S1 says only that players answered "a series of questions probing StarCraft experience, age, and country": the wording of the hours questions is not published, and neither source says that implausible hours were removed.
- **Context.** Survey games had to be played on StarCraft 2 version 1.3.6.19269. Neither the paper nor Materials S1 gives the survey date; the only dates are the professional games (July-August 2011) and the ethics study number 2011s0302. Survey players came from 77 countries, were aged 16-44 (median 21, mean 21.6) and almost all male (3,276 men, 29 women). The study is observational, and league is an ordinal skill measure.
- **Variable definitions (Materials S1).** The paper defines most behaviour variables per minute; this file has them per timestamp. UniqueHotkeys is "the number of keys used for assignment throughout the game" and UniqueUnitsMade the "number of different unit types ... produced in game". TotalMapExplored is defined as a count of unique grid locations "per minute", but the file has only whole numbers (5-58), as for the other two (0-10, 2-13). Games last 5 to 40 minutes, and game length is not in the file.
- League sizes in the paper match this file: 167, 347, 553, 811, 806, 621, (35 GrandMaster, excluded), 55.

## Corrections and checks (ours)

- **GapBetweenPACs and ActionLatency are in timestamps, not milliseconds.** 1 timestamp is about 1000 / 88.5 = 11.3 ms. ActionLatency mean 63.74 × 11.3 = 720 ms, against 719.94 ms in the paper (Figure S1). GapBetweenPACs mean 40.36 × 11.3 = 456 ms, against 0.46 s in the paper (Figure S5). A 64 ms latency would also be faster than human reaction time.
- **Per-minute rates.** A rate per timestamp × 5,310 (88.5 × 60) is a rate per minute. NumberOfPACs mean 0.0035 × 5,310 = 18.6 per minute, against 18.4 in the paper (Figure S3). APM is already per minute.
- **Duplicate.** GameID 4064 and 4075 are identical in all 19 other columns (both Diamond). The paper counts both; module 01 drops 4075.
- **Whole-game counts.** UniqueHotkeys, TotalMapExplored and UniqueUnitsMade are counts per game, not per timestamp as UCI writes (see Materials S1 above). They depend partly on game length, which is not in the file.
- **Implausible hours.** Module 01 sets HoursPerWeek above 100 (112, 140 and 168) and TotalHours above 8,760 (7 values: 9,000, 10,000, 10,260, 18,000, 20,000, 25,000 and 1,000,000) to missing and imputes them. 8,760 hours is one year of nonstop play. StarCraft 2 was released on 27 July 2010, about 13 months before the professional games, so these values need at least 22 hours of play a day; even if the survey ran until December 2011 they need about 17. The same 7 values are flagged by a robust rule on the log scale (median + 3.5 MAD = 7,047 hours). See the module 01 conclusion.

## References

- Blair M, Thompson J, Henrey A, Chen B (2013). SkillCraft1 Master Table Dataset. UCI Machine Learning Repository. doi:10.24432/C5161N
- Thompson JJ, Blair MR, Chen L, Henrey AJ (2013). Video Game Telemetry as a Critical Tool in the Study of Complex Skill Learning. PLoS ONE 8(9): e75129. doi:10.1371/journal.pone.0075129
- Thompson JJ, Blair MR, Chen L, Henrey AJ (2013). Materials S1: Supplemental Materials and Methods. PLoS ONE 8(9): e75129. doi:10.1371/journal.pone.0075129.s017
- Salvucci DD, Goldberg JH (2000). Identifying fixations and saccades in eye-tracking protocols. Proceedings of the 2000 Symposium on Eye Tracking Research & Applications (ETRA), 71-78. doi:10.1145/355017.355028
