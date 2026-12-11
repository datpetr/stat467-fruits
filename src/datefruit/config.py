"""Paths and variable sets shared by all modules. Suggested: change values here only."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "dates.csv"
PROCESSED = ROOT / "data" / "processed"
CLEAN_RAW = PROCESSED / "clean_raw.csv"   # original units, rows after cleaning
CLEAN_Z = PROCESSED / "clean_z.csv"       # Yeo-Johnson then standardized predictors
CLEANING_LOG = PROCESSED / "cleaning_log.csv"
FLAGGED_OUTLIERS = PROCESSED / "flagged_outliers.csv"  # fruit beyond chi-square 0.999 (kept; drop them for robustness reruns)
FIGURES = ROOT / "figures"

SEED = 467

GROUP = "Class"            # 7 cultivars
PCR_TARGET = "MAJOR_AXIS"  # continuous target for principal components regression
DISCRETE = "AREA"          # pixel count; discrete variable for the course requirement

# P13: the 13 continuous predictors used by every multivariate method (suggested).
PREDICTORS = ['MINOR_AXIS', 'MeanRR', 'MeanRG', 'MeanRB', 'StdDevRR', 'StdDevRG', 'StdDevRB', 'SkewRR', 'SkewRG', 'SkewRB', 'KurtosisRR', 'KurtosisRG', 'KurtosisRB']

# 19 variables kept out of the predictors, with the reason.
# Leakage = calculated from the PCR target. High correlation alone is not leakage; those are left out by choice.
_LEAK = "leakage: calculated from MAJOR_AXIS, the PCR target"
_CHOICE = "left out by choice (size measurement; we predict length from width and colour)"
DROPPED = {
    "ALLdaub4RR": "rescaled copy of MeanRR (half of it, r = 1.0)",
    "ALLdaub4RG": "rescaled copy of MeanRG (half of it, r = 1.0)",
    "ALLdaub4RB": "rescaled copy of MeanRB (half of it, r = 1.0)",
    "EntropyRR": "variance inflation factor 259.6 in the 19-variable set; scale from -1e8 to -1e11",
    "EntropyRG": "variance inflation factor 316.9 in the 19-variable set; scale from -1e8 to -1e11",
    "EntropyRB": "variance inflation factor 90.8 in the 19-variable set; scale from -1e8 to -1e11",
    "SHAPEFACTOR_1": _LEAK,
    "SHAPEFACTOR_3": _LEAK,
    "SHAPEFACTOR_4": _LEAK,
    "ASPECT_RATIO": _LEAK,
    "ECCENTRICITY": _LEAK,
    "COMPACTNESS": _LEAK,
    "PERIMETER": _CHOICE,
    "CONVEX_AREA": _CHOICE,
    "EQDIASQ": _CHOICE + "; exact function of AREA",
    "SHAPEFACTOR_2": _CHOICE + "; MINOR_AXIS / AREA",
    "ROUNDNESS": "left out by choice (shape ratio of AREA and PERIMETER)",
    "SOLIDITY": "left out by choice (shape descriptor; adding it did not improve LDA or QDA, D06)",
    "EXTENT": "left out by choice (shape descriptor; adding it did not improve LDA or QDA, D06)",
}

# One fruit with MINOR_AXIS = 2.28 px (all others 228 to 766) is suggested for removal.
ABNORMAL_MINOR_AXIS_MAX = 10.0

# Variable sets for the two-sample test and for CCA.
TWO_SAMPLE_GROUPS = ("DOKOL", "SAFAVI")
ONE_SAMPLE_VARS = ["MINOR_AXIS", "MeanRR", "MeanRG"]
CCA_SET_A = ["MeanRR", "MeanRG", "MeanRB", "StdDevRR", "StdDevRG", "StdDevRB"]
CCA_SET_B = ["SkewRR", "SkewRG", "SkewRB", "KurtosisRR", "KurtosisRG", "KurtosisRB"]
