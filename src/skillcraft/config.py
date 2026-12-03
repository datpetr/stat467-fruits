"""Paths and constants shared by all modules. Change values here only."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = ROOT / "data" / "raw" / "SkillCraft1_Dataset.csv"
DATA_PROCESSED = ROOT / "data" / "processed"
CLEAN_RAW = DATA_PROCESSED / "clean_raw.csv"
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
BACKGROUND_VARS = ["Age", "HoursPerWeek", "TotalHours"]
# Behaviour variables with 26-67% zeros (module 01): zero flag plus positive part.
ZERO_INFLATED_VARS = ["MinimapAttacks", "ComplexUnitsMade", "ComplexAbilitiesUsed"]
# Values above these limits are set to missing (module 01).
# HoursPerWeek: gap in the sorted values (98, then 112).
# TotalHours: one year of 24/7 play; SC2 was released 13 months before the data.
MAX_HOURS_PER_WEEK = 100
MAX_TOTAL_HOURS = 8_760

# LeagueIndex 1-8 merged into four groups (bins are right-closed).
LEAGUE4_BINS = [0, 2, 4, 6, 8]
LEAGUE4_LABELS = ["Bronze-Silver", "Gold-Platinum", "Diamond-Master", "GM-Pro"]

# EM algorithm used by Little's MCAR test (module 01).
EM_TOL = 1e-6
EM_MAX_ITER = 500

# Predictive mean matching (module 01): number of nearest donors per missing value.
PMM_DONORS = 5
