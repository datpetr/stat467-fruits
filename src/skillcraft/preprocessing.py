"""Module 01: loading, cleaning and transforming the data.

Only this file writes to data/processed/. Every other module reads those files.
"""

import pandas as pd

from skillcraft import config


def load_raw() -> pd.DataFrame:
    """Read the raw CSV. The value '?' means missing."""
    return pd.read_csv(config.DATA_RAW, na_values=["?"])


def drop_flagged_games(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Drop config.DROP_GAME_IDS.

    Returns the cleaned frame and a log with columns GameID, reason.
    Expected: 3,395 rows in, 3,385 rows out.
    """
    raise NotImplementedError


def add_league4(df: pd.DataFrame) -> pd.DataFrame:
    """Add column league4 from LeagueIndex using config.LEAGUE4_BINS and labels.

    Expected group sizes: 514 / 1,362 / 1,419 / 90.
    """
    raise NotImplementedError


def missing_table(df: pd.DataFrame) -> pd.DataFrame:
    """Missing count and percent per column."""
    raise NotImplementedError


def little_mcar_test(df: pd.DataFrame) -> tuple[float, int, float]:
    """Little's MCAR test. Returns (chi2, degrees of freedom, p-value).

    Expected: reject (p near 0). Missingness depends on league.
    """
    raise NotImplementedError


def yeo_johnson_standardize(df: pd.DataFrame) -> pd.DataFrame:
    """Yeo-Johnson transform, then standardize, the 15 behaviour variables.

    Expected: |skew| < 1 for all 15 variables afterwards.
    """
    raise NotImplementedError


def build_clean_datasets() -> None:
    """Write clean_raw.csv, clean_z.csv and cleaning_log.csv to data/processed/."""
    raise NotImplementedError
