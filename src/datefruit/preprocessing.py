"""Module 01: data cleaning. Stubs: each owner writes the body. Return values are described."""

import pandas as pd


def load_raw() -> pd.DataFrame:
    """Read data/raw/dates.csv. Expected shape (898, 35)."""
    raise NotImplementedError


def drop_abnormal(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Drop the fruit with MINOR_AXIS below config.ABNORMAL_MINOR_AXIS_MAX.
    Returns (clean rows, log of dropped rows with reason). Expected: 897 rows, 1 logged."""
    raise NotImplementedError


def quality_table(df: pd.DataFrame) -> pd.DataFrame:
    """Missing values, duplicate rows, min, max, skew per column. Expected: 0 missing, 0 duplicates."""
    raise NotImplementedError


def yeo_johnson_standardize(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    """Yeo-Johnson per column, then z-score. Expected: |skew| smaller after for most columns."""
    raise NotImplementedError


def build_clean_datasets() -> None:
    """Write data/processed/clean_raw.csv, clean_z.csv, cleaning_log.csv."""
    raise NotImplementedError
