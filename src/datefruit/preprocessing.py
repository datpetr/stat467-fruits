"""Module 01: data cleaning.

Row identity: the raw file has no id column and stays untouched, so a fruit is identified by its
0-based row position in data/raw/dates.csv, called `raw_row` in the log files.
The cleaned files carry it in a `raw_row` column, so rows can be sorted or filtered safely (the raw file is sorted by class).
"""

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import adjusted_rand_score
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PowerTransformer, QuantileTransformer, RobustScaler, StandardScaler

from datefruit import config


def load_raw() -> pd.DataFrame:
    """Read data/raw/dates.csv. Expected shape (898, 35)."""
    return pd.read_csv(config.RAW)


def drop_abnormal(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Drop fruit with MINOR_AXIS below config.ABNORMAL_MINOR_AXIS_MAX.
    Returns (clean rows with the raw index kept, log of dropped rows with reason). Expected: 897 rows, 1 logged."""
    bad = df["MINOR_AXIS"] < config.ABNORMAL_MINOR_AXIS_MAX
    log = df.loc[bad, ["MINOR_AXIS", "MAJOR_AXIS", "AREA", config.GROUP]].rename_axis("raw_row").reset_index()
    log["reason"] = f"MINOR_AXIS below {config.ABNORMAL_MINOR_AXIS_MAX} px; all other fruit are 228 to 766"
    return df.loc[~bad], log


def quality_table(df: pd.DataFrame) -> pd.DataFrame:
    """Missing values, duplicate rows, min, max, skew per column. Expected: 0 missing, 0 duplicates."""
    num = df.select_dtypes("number")
    t = pd.DataFrame({"missing": df.isna().sum(), "min": num.min(), "max": num.max(), "skew": num.skew()})
    t.attrs["duplicate_rows"] = int(df.duplicated().sum())
    return t


def yeo_johnson_standardize(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    """Yeo-Johnson per column, then z-score. Expected: |skew| smaller after for most columns."""
    z = PowerTransformer(method="yeo-johnson", standardize=True).fit_transform(df[cols])
    return pd.DataFrame(z, columns=cols, index=df.index)


def tail_check(z: pd.DataFrame, max_skew: float = 1.0, max_kurt: float = 3.0) -> pd.DataFrame:
    """Rule: after the transform, flag a variable with |skew| > max_skew or excess kurtosis > max_kurt.
    A flagged variable gets a second step (winsorize at the 1st and 99th percentile, or log) logged in docs/decisions.md.
    Expected: nothing flagged."""
    t = pd.DataFrame({"skew": z.skew(), "excess_kurtosis": z.kurt()})
    t["flagged"] = (t["skew"].abs() > max_skew) | (t["excess_kurtosis"] > max_kurt)
    return t


def flag_outliers(z: pd.DataFrame, alpha: float = 0.001) -> pd.DataFrame:
    """Squared Mahalanobis distance of the standardized predictors; flag those beyond chi-square(1 - alpha, p).
    Returns the flagged rows (index = raw row) sorted by distance. Expected: 11 fruit. They are kept in the data."""
    x = z.to_numpy() - z.to_numpy().mean(axis=0)
    d2 = np.einsum("ij,jk,ik->i", x, np.linalg.inv(np.cov(x.T)), x)
    limit = stats.chi2.ppf(1 - alpha, z.shape[1])
    out = pd.DataFrame({"raw_row": z.index, "d2": d2, "limit": limit})
    return out[out["d2"] > limit].sort_values("d2", ascending=False).reset_index(drop=True)


def drop_flagged(df: pd.DataFrame) -> pd.DataFrame:
    """Robustness helper: remove the fruit listed in flagged_outliers.csv, matched by the raw_row column, so row order
    and earlier filtering do not matter. Expected: 897 rows in, 886 out."""
    flagged = pd.read_csv(config.FLAGGED_OUTLIERS)["raw_row"]
    return df[~df["raw_row"].isin(flagged)]


def compare_transforms(df: pd.DataFrame, cols: list[str], group: str) -> pd.DataFrame:
    """Raw, z-score, median/IQR, Yeo-Johnson + z, quantile-to-normal: shape, extreme cells, k-means ARI, LDA CV accuracy.
    Expected: z and median/IQR keep the raw shape; Yeo-Johnson has the smallest skew and the best LDA accuracy.
    The LDA accuracy refits the transform inside each training fold; the shape and k-means columns use all rows."""
    x, y = df[cols], df[group]
    options = {"raw": None, "z-score": StandardScaler(), "median/IQR": RobustScaler(),
               "Yeo-Johnson + z": PowerTransformer("yeo-johnson"),
               "quantile to normal": QuantileTransformer(output_distribution="normal", n_quantiles=len(df) * 4 // 5, random_state=config.SEED)}
    cv = StratifiedKFold(5, shuffle=True, random_state=config.SEED)
    rows = []
    for name, scaler in options.items():
        a = x.to_numpy() if scaler is None else scaler.fit_transform(x)
        med, mad = np.median(a, axis=0), stats.median_abs_deviation(a, axis=0, scale="normal")
        km = KMeans(y.nunique(), n_init=10, random_state=config.SEED).fit(a)
        model = LinearDiscriminantAnalysis() if scaler is None else make_pipeline(scaler, LinearDiscriminantAnalysis())
        rows.append({"option": name, "max_abs_skew": pd.DataFrame(a).skew().abs().max(),
                     "mean_abs_excess_kurtosis": pd.DataFrame(a).kurt().abs().mean(),
                     "extreme_cells": int((np.abs((a - med) / mad) > 3.5).sum()),
                     "kmeans_ARI": adjusted_rand_score(y, km.labels_),
                     "LDA_cv_accuracy": cross_val_score(model, x, y, cv=cv).mean()})
    return pd.DataFrame(rows).set_index("option").round(3)


def shape_formula_check(df: pd.DataFrame) -> pd.Series:
    """Correlation of each shape variable with its formula from AREA, PERIMETER, MAJOR_AXIS, MINOR_AXIS.
    A value near 1 means the variable adds no information. Expected: 1.0 for the nine tested; SOLIDITY, EXTENT
    and CONVEX_AREA cannot be derived from those four."""
    a, p, big, small = df["AREA"], df["PERIMETER"], df["MAJOR_AXIS"], df["MINOR_AXIS"]
    formulas = {"ASPECT_RATIO": big / small, "ECCENTRICITY": np.sqrt(1 - (small / big) ** 2),
                "COMPACTNESS": np.sqrt(4 * a / np.pi) / big, "ROUNDNESS": 4 * np.pi * a / p**2,
                "SHAPEFACTOR_1": big / a, "SHAPEFACTOR_2": small / a, "SHAPEFACTOR_3": a / ((big / 2) ** 2 * np.pi),
                "SHAPEFACTOR_4": 4 * a / (np.pi * big * small), "EQDIASQ": np.sqrt(4 * a / np.pi)}
    return pd.Series({k: df[k].corr(v) for k, v in formulas.items()})


def build_clean_datasets() -> None:
    """Write data/processed/clean_raw.csv, clean_z.csv, cleaning_log.csv, flagged_outliers.csv."""
    clean, log = drop_abnormal(load_raw())
    config.PROCESSED.mkdir(parents=True, exist_ok=True)
    z = yeo_johnson_standardize(clean, config.PREDICTORS)
    flag_outliers(z).merge(clean[[config.GROUP]], left_on="raw_row", right_index=True).to_csv(config.FLAGGED_OUTLIERS, index=False)
    keep = config.PREDICTORS + [config.PCR_TARGET, config.DISCRETE, config.GROUP]
    clean[keep].rename_axis("raw_row").to_csv(config.CLEAN_RAW)
    z.assign(**{config.GROUP: clean[config.GROUP]}).rename_axis("raw_row").to_csv(config.CLEAN_Z)
    log.to_csv(config.CLEANING_LOG, index=False)
