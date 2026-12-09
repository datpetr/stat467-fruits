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

# 19 variables kept out of the predictors, with the suggested reason.
DROPPED = {
    "ALLdaub4RR": "correlation 1.0 with MeanRR (duplicate)",
    "ALLdaub4RG": "correlation 1.0 with MeanRG (duplicate)",
    "ALLdaub4RB": "correlation 1.0 with MeanRB (duplicate)",
    "EntropyRR": "variance inflation factor 259.6 in the 19-variable set; scale from -1e8 to -1e11",
    "EntropyRG": "variance inflation factor 316.9 in the 19-variable set; scale from -1e8 to -1e11",
    "EntropyRB": "variance inflation factor 90.8 in the 19-variable set; scale from -1e8 to -1e11",
    "PERIMETER": "abs(r) 0.82 to 0.97 with MAJOR_AXIS: would leak the PCR target",
    "EQDIASQ": "abs(r) 0.82 to 0.97 with MAJOR_AXIS: would leak the PCR target",
    "CONVEX_AREA": "abs(r) 0.82 to 0.97 with MAJOR_AXIS: would leak the PCR target",
    "SHAPEFACTOR_1": "abs(r) 0.82 to 0.97 with MAJOR_AXIS: would leak the PCR target",
    "SHAPEFACTOR_2": "abs(r) 0.82 to 0.97 with MAJOR_AXIS: would leak the PCR target",
    "ECCENTRICITY": "shape descriptor of the same outline (formula not tested)",
    "ASPECT_RATIO": "shape descriptor of the same outline (formula not tested)",
    "ROUNDNESS": "shape descriptor of the same outline (formula not tested)",
    "COMPACTNESS": "shape descriptor of the same outline (formula not tested)",
    "SOLIDITY": "shape descriptor of the same outline (formula not tested)",
    "EXTENT": "shape descriptor of the same outline (formula not tested)",
    "SHAPEFACTOR_3": "shape descriptor of the same outline (formula not tested)",
    "SHAPEFACTOR_4": "shape descriptor of the same outline (formula not tested)",
}

# One fruit with MINOR_AXIS = 2.28 px (all others 228 to 766) is suggested for removal.
ABNORMAL_MINOR_AXIS_MAX = 10.0

# Variable sets for the two-sample test and for CCA.
TWO_SAMPLE_GROUPS = ("DOKOL", "SAFAVI")
ONE_SAMPLE_VARS = ["MINOR_AXIS", "MeanRR", "MeanRG"]
CCA_SET_A = ["MeanRR", "MeanRG", "MeanRB", "StdDevRR", "StdDevRG", "StdDevRB"]
CCA_SET_B = ["SkewRR", "SkewRG", "SkewRB", "KurtosisRR", "KurtosisRG", "KurtosisRB"]
