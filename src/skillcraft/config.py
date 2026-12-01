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

# GameIDs removed in module 01 (extreme or impossible values).
# Each needs a logged reason.
DROP_GAME_IDS = [1172, 2183, 2652, 4064, 4075, 5247, 7011, 7988, 8236, 8750]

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

# LeagueIndex 1-8 merged into four groups (bins are right-closed).
LEAGUE4_BINS = [0, 2, 4, 6, 8]
LEAGUE4_LABELS = ["Bronze-Silver", "Gold-Platinum", "Diamond-Master", "GM-Pro"]
