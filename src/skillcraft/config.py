"""Paths and constants shared by all modules. Change values here only."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = ROOT / "data" / "raw" / "SkillCraft1_Dataset.csv"
DATA_PROCESSED = ROOT / "data" / "processed"
CLEAN_RAW = DATA_PROCESSED / "clean_raw.csv"
# clean_raw.csv with the PMM values set back to missing (178 values).
CLEAN_RAW_NO_IMPUTATION = DATA_PROCESSED / "clean_raw_no_imputation.csv"
CLEAN_Z = DATA_PROCESSED / "clean_z.csv"
CLEANING_LOG = DATA_PROCESSED / "cleaning_log.csv"
FIGURES = ROOT / "figures"

SEED = 467

# GameIDs removed in module 01, each with its logged reason.
DROP_GAME_REASONS = {4075: "exact duplicate of GameID 4064 in all 19 other columns"}
DROP_GAME_IDS = list(DROP_GAME_REASONS)

BEHAVIOUR_VARS = [
    "APM",
    "SelectByHotkeys",
    "AssignToHotkeys",
    "UniqueHotkeys",
    "MinimapAttacks",
    "MinimapRightClicks",
    "NumberOfPACs",
    "GapBetweenPACs",
    "ActionLatency",
    "ActionsInPAC",
    "TotalMapExplored",
    "WorkersMade",
    "UniqueUnitsMade",
    "ComplexUnitsMade",
    "ComplexAbilitiesUsed",
]
# Subset for league tasks (LDA, QDA, PCR, grouping). Dropped: MinimapRightClicks and
# ComplexUnitsMade, which add no league information (ordinal logit LR test p = 0.82;
# docs/analysis/assumptions_and_grouping.md).
LEAGUE_VARS = [
    "APM",
    "SelectByHotkeys",
    "AssignToHotkeys",
    "UniqueHotkeys",
    "MinimapAttacks",
    "NumberOfPACs",
    "GapBetweenPACs",
    "ActionLatency",
    "ActionsInPAC",
    "TotalMapExplored",
    "WorkersMade",
    "UniqueUnitsMade",
    "ComplexAbilitiesUsed",
]
BACKGROUND_VARS = ["Age", "HoursPerWeek", "TotalHours"]
# Behaviour variables with 26-67% zeros (module 01); report results without them too.
ZERO_INFLATED_VARS = ["MinimapAttacks", "ComplexUnitsMade", "ComplexAbilitiesUsed"]
# Values above these limits are set to missing (module 01).
# HoursPerWeek: gap in the sorted values (98, then 112).
# TotalHours: one year of 24/7 play; SC2 was released 13 months before the data.
MAX_HOURS_PER_WEEK = 100
MAX_TOTAL_HOURS = 8_760

# League groups (bins are right-closed): only GrandMaster (35) and Pro (55) merge,
# chosen by BIC and AIC with every group >= 75 rows (docs/analysis/).
LEAGUE_GROUP_BINS = [0, 1, 2, 3, 4, 5, 6, 8]
LEAGUE_GROUP_LABELS = [
    "Bronze",
    "Silver",
    "Gold",
    "Platinum",
    "Diamond",
    "Master",
    "GM-Pro",
]
# Names of the 8 leagues, LeagueIndex 1-8 (module 02 shows them unmerged).
LEAGUE_LABELS = [
    "Bronze",
    "Silver",
    "Gold",
    "Platinum",
    "Diamond",
    "Master",
    "GrandMaster",
    "Pro",
]

# EM algorithm used by Little's MCAR test (module 01).
EM_TOL = 1e-6
EM_MAX_ITER = 500

# Predictive mean matching (module 01): number of nearest donors per missing value.
PMM_DONORS = 5
