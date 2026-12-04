import numpy as np
import pandas as pd
from scipy.stats import skew

from skillcraft import config
from skillcraft.preprocessing import (
    build_clean_datasets,
    drop_flagged_games,
    impute_background_pmm,
    league_group,
    little_mcar_test,
    load_raw,
    missing_table,
    set_impossible_missing,
    split_zero_inflated,
    yeo_johnson_standardize,
)


def _data() -> pd.DataFrame:
    rng = np.random.default_rng(config.SEED)
    return pd.DataFrame(rng.normal(size=(600, 4)), columns=list("abcd"))


def test_little_keeps_mcar():
    """Values deleted by a coin flip: the test should not reject."""
    df = _data()
    rng = np.random.default_rng(config.SEED + 1)
    df.loc[rng.random(len(df)) < 0.1, ["c", "d"]] = np.nan
    chi2_value, dof, p = little_mcar_test(df)
    assert dof == 2
    assert p > 0.01, (chi2_value, p)


def test_little_rejects_when_missingness_depends_on_a():
    """c and d deleted when a is large: the test should reject."""
    df = _data()
    df.loc[df["a"] > 1.0, ["c", "d"]] = np.nan
    _, _, p = little_mcar_test(df)
    assert p < 0.001


def test_pmm_fills_with_observed_values():
    """Imputed values are copies of observed ones; observed values are unchanged."""
    rng = np.random.default_rng(config.SEED)
    n = 300
    z = pd.DataFrame(rng.normal(size=(n, 15)), columns=config.BEHAVIOUR_VARS)
    df = pd.DataFrame({"LeagueIndex": rng.integers(1, 9, size=n)})
    df["Age"] = rng.integers(16, 45, size=n).astype(float)
    df["HoursPerWeek"] = rng.integers(0, 60, size=n).astype(float)
    df["TotalHours"] = rng.integers(10, 5000, size=n).astype(float)
    df.loc[:9, config.BACKGROUND_VARS] = np.nan
    out = impute_background_pmm(df, z)
    assert out["background_imputed"].sum() == 10
    assert out[config.BACKGROUND_VARS].isna().sum().sum() == 0
    for col in config.BACKGROUND_VARS:
        observed = df[col].dropna()
        assert out.loc[:9, col].isin(observed).all()
        assert (out.loc[10:, col] == df.loc[10:, col]).all()


def test_reference_values_on_raw_file():
    """Reference values of module 01 on the real file."""
    raw = load_raw()
    assert missing_table(raw).loc["Age", "n_missing"] == 55
    cleaned, drop_log = drop_flagged_games(raw)
    assert len(cleaned) == 3394
    assert drop_log["GameID"].tolist() == [4075]
    cleaned, missing_log = set_impossible_missing(cleaned)
    expected = [72, 2000, 2246, 3733, 4817, 5140, 5610, 6020, 6242, 6518]
    assert sorted(missing_log["GameID"]) == expected
    sizes = league_group(cleaned["LeagueIndex"]).value_counts()
    expected_sizes = [167, 347, 553, 811, 805, 621, 90]
    assert sizes.reindex(config.LEAGUE_GROUP_LABELS).tolist() == expected_sizes
    assert len(config.LEAGUE_VARS) == 13
    assert set(config.LEAGUE_VARS) <= set(config.BEHAVIOUR_VARS)
    z = yeo_johnson_standardize(cleaned)
    assert z.apply(skew).abs().max() < 1


def test_build_clean_datasets_writes_three_files(tmp_path, monkeypatch):
    """The three files are written with the reference row counts."""
    monkeypatch.setattr(config, "DATA_PROCESSED", tmp_path)
    monkeypatch.setattr(config, "CLEAN_RAW", tmp_path / "clean_raw.csv")
    monkeypatch.setattr(config, "CLEAN_Z", tmp_path / "clean_z.csv")
    monkeypatch.setattr(config, "CLEANING_LOG", tmp_path / "cleaning_log.csv")
    build_clean_datasets()
    clean_raw = pd.read_csv(tmp_path / "clean_raw.csv")
    clean_z = pd.read_csv(tmp_path / "clean_z.csv")
    log = pd.read_csv(tmp_path / "cleaning_log.csv")
    assert len(clean_raw) == len(clean_z) == 3394
    assert clean_raw["background_imputed"].sum() == 67
    assert clean_raw[config.BACKGROUND_VARS].isna().sum().sum() == 0
    assert len(log) == 11
    assert clean_raw.shape == (3394, 21)
    assert clean_z.shape == (3394, 19)
    assert "GameID" not in clean_z.columns
    assert clean_z.isna().sum().sum() == 0
    assert (clean_z["LeagueIndex"] == clean_raw["LeagueIndex"]).all()
    background_z = clean_z[[f"{c}_z" for c in config.BACKGROUND_VARS]]
    assert (background_z.mean().abs() < 1e-9).all()
    assert (background_z.apply(skew).abs() < 0.2).all()


def test_split_zero_inflated_counts_and_standardizes():
    """Zero counts match the raw file; the positive part has mean 0 and SD 1."""
    cleaned, _ = drop_flagged_games(load_raw())
    out = split_zero_inflated(cleaned)
    zeros = [out[f"{c}_is_zero"].sum() for c in config.ZERO_INFLATED_VARS]
    assert zeros == [877, 2281, 1552]
    for col in config.ZERO_INFLATED_VARS:
        assert out[f"{col}_pos_z"].isna().sum() == out[f"{col}_is_zero"].sum()
        pos = out[f"{col}_pos_z"].dropna()
        assert abs(pos.mean()) < 1e-9
        assert abs(pos.std() - 1) < 1e-3
        assert abs(skew(pos)) < 0.3
