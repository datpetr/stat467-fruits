"""Module 01: loading, cleaning and transforming the data.

Only this file writes to data/processed/. Every other module reads those files.
"""

import numpy as np
import pandas as pd
from scipy.stats import chi2
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PowerTransformer

from skillcraft import config

_LOG_COLUMNS = ["GameID", "action", "variable", "reason"]


def load_raw() -> pd.DataFrame:
    """Read the raw CSV. The value '?' means missing."""
    return pd.read_csv(config.DATA_RAW, na_values=["?"])


def drop_flagged_games(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Drop config.DROP_GAME_IDS.

    Returns the cleaned frame and a log with columns GameID, action, variable, reason.
    Expected: 3,395 rows in, 3,394 rows out (4064 is kept, 4075 is dropped).
    """
    flagged = df["GameID"].isin(config.DROP_GAME_IDS)
    rows = [
        {
            "GameID": game_id,
            "action": "drop_row",
            "variable": "",
            "reason": config.DROP_GAME_REASONS[game_id],
        }
        for game_id in df.loc[flagged, "GameID"]
    ]
    return df[~flagged].reset_index(drop=True), pd.DataFrame(rows, columns=_LOG_COLUMNS)


def set_impossible_missing(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Set HoursPerWeek and TotalHours above their config limits to missing.

    Returns the frame and a log with columns GameID, action, variable, reason.
    Expected: 4 values set to missing (GameIDs 2000, 3733, 4817, 5140).
    """
    out = df.copy()
    limits = {
        "HoursPerWeek": config.MAX_HOURS_PER_WEEK,
        "TotalHours": config.MAX_TOTAL_HOURS,
    }
    rows = []
    for col, limit in limits.items():
        too_high = out[col] > limit
        for game_id, value in zip(
            out.loc[too_high, "GameID"], out.loc[too_high, col], strict=True
        ):
            reason = f"{col} = {value:,.0f} is above {limit:,}"
            rows.append(
                {
                    "GameID": game_id,
                    "action": "set_missing",
                    "variable": col,
                    "reason": reason,
                }
            )
        out.loc[too_high, col] = np.nan
    return out, pd.DataFrame(rows, columns=_LOG_COLUMNS)


def add_league4(df: pd.DataFrame) -> pd.DataFrame:
    """Add column league4 from LeagueIndex using config.LEAGUE4_BINS and labels.

    Expected group sizes: 514 / 1,364 / 1,426 / 90.
    """
    out = df.copy()
    out["league4"] = pd.cut(
        out["LeagueIndex"], bins=config.LEAGUE4_BINS, labels=config.LEAGUE4_LABELS
    )
    return out


def missing_table(df: pd.DataFrame) -> pd.DataFrame:
    """Missing count and percent per column. Expected on raw data: Age 55, 1.62."""
    count = df.isna().sum()
    return pd.DataFrame(
        {"n_missing": count, "percent": (count / len(df) * 100).round(2)}
    )


def _em_mean_cov(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """EM estimate of the mean vector and covariance matrix with NaN as missing.

    E-step: fill each missing block with its regression on the observed block.
    M-step: recompute mean and covariance from the filled data.
    """
    n, k = x.shape
    mu = np.nanmean(x, axis=0)
    sigma = np.diag(np.nanvar(x, axis=0))
    for _ in range(config.EM_MAX_ITER):
        sum_x = np.zeros(k)
        sum_xx = np.zeros((k, k))
        for i in range(n):
            obs = ~np.isnan(x[i])
            mis = ~obs
            filled = x[i].copy()
            extra = np.zeros((k, k))
            if mis.any():
                s_oo = sigma[np.ix_(obs, obs)]
                s_mo = sigma[np.ix_(mis, obs)]
                reg = s_mo @ np.linalg.inv(s_oo)
                filled[mis] = mu[mis] + reg @ (x[i, obs] - mu[obs])
                extra[np.ix_(mis, mis)] = sigma[np.ix_(mis, mis)] - reg @ s_mo.T
            sum_x += filled
            sum_xx += np.outer(filled, filled) + extra
        new_mu = sum_x / n
        new_sigma = sum_xx / n - np.outer(new_mu, new_mu)
        change = np.abs(new_mu - mu).max()
        mu, sigma = new_mu, new_sigma
        if change < config.EM_TOL:
            break
    return mu, sigma


def little_mcar_test(df: pd.DataFrame) -> tuple[float, int, float]:
    """Little's MCAR test. Returns (chi2, degrees of freedom, p-value).

    df holds only the numeric columns to test, with NaN for missing values.
    Expected: reject (p near 0). Missingness depends on league.
    """
    x = df.to_numpy(dtype=float)
    mu, sigma = _em_mean_cov(x)
    patterns = pd.Series(map(tuple, ~np.isnan(x)))
    statistic = 0.0
    dof = -x.shape[1]
    for pattern, rows in patterns.groupby(patterns):
        obs = np.array(pattern)
        if not obs.any():
            continue
        diff = x[np.ix_(rows.index, np.flatnonzero(obs))].mean(axis=0) - mu[obs]
        s_oo = sigma[np.ix_(obs, obs)]
        statistic += len(rows) * diff @ np.linalg.inv(s_oo) @ diff
        dof += int(obs.sum())
    return float(statistic), dof, float(chi2.sf(statistic, dof))


def impute_background_pmm(df: pd.DataFrame, z: pd.DataFrame) -> pd.DataFrame:
    """Fill missing Age, HoursPerWeek, TotalHours by PMM; add column background_imputed.

    Expected: 57 rows flagged, no missing values left in the three columns.
    """
    rng = np.random.default_rng(config.SEED)
    out = df.copy()
    out["background_imputed"] = df[config.BACKGROUND_VARS].isna().any(axis=1)
    league = df["LeagueIndex"].to_numpy().reshape(-1, 1)
    predictors = np.hstack([z.to_numpy(), league])
    for col in config.BACKGROUND_VARS:
        values = np.log1p(df[col]) if col == "TotalHours" else df[col]
        missing = values.isna().to_numpy()
        model = LinearRegression().fit(predictors[~missing], values[~missing])
        pred_known = model.predict(predictors[~missing])
        donors = values[~missing].to_numpy()
        filled = []
        for pred in model.predict(predictors[missing]):
            nearest = np.argsort(np.abs(pred_known - pred))[: config.PMM_DONORS]
            filled.append(donors[rng.choice(nearest)])
        if col == "TotalHours":
            filled = np.expm1(filled).round()
        out.loc[missing, col] = filled
    return out


def yeo_johnson_standardize(
    df: pd.DataFrame, columns: list[str] | None = None
) -> pd.DataFrame:
    """Scale by the SD, then Yeo-Johnson transform and standardize the columns.

    Default columns: the 15 behaviour variables. Expected: |skew| < 1 for all of them.
    """
    columns = columns or config.BEHAVIOUR_VARS
    x = df[columns]
    z = PowerTransformer(method="yeo-johnson", standardize=True).fit_transform(
        x / x.std()
    )
    return pd.DataFrame(z, columns=columns, index=df.index)


def split_zero_inflated(df: pd.DataFrame) -> pd.DataFrame:
    """Zero flag and standardized Yeo-Johnson of the positive part, per variable.

    Columns <var>_is_zero (0/1) and <var>_pos_z (NaN where the value is 0).
    Expected: 877, 2,281 and 1,552 zeros for the three variables.
    """
    out = pd.DataFrame(index=df.index)
    for col in config.ZERO_INFLATED_VARS:
        positive = df[col] > 0
        values = df.loc[positive, col]
        scaled = (values / values.std()).to_frame()
        out[f"{col}_is_zero"] = (~positive).astype(int)
        out[f"{col}_pos_z"] = np.nan
        out.loc[positive, f"{col}_pos_z"] = PowerTransformer().fit_transform(scaled)[
            :, 0
        ]
    return out


def build_clean_datasets() -> None:
    """Write clean_raw.csv, clean_z.csv and cleaning_log.csv to data/processed/.

    Expected: 3,394 rows, 61 rows with background_imputed, league4 514/1364/1426/90,
    clean_z with 26 columns (LeagueIndex, league4, 15 z-scores, 3 zero flags,
    3 positive parts, 3 background z-scores) and no GameID; rows match clean_raw.
    """
    cleaned, drop_log = drop_flagged_games(load_raw())
    cleaned, missing_log = set_impossible_missing(cleaned)
    z = yeo_johnson_standardize(cleaned)
    clean_raw = add_league4(impute_background_pmm(cleaned, z))
    background_z = yeo_johnson_standardize(clean_raw, config.BACKGROUND_VARS)
    clean_z = pd.concat(
        [z, split_zero_inflated(cleaned), background_z.add_suffix("_z")], axis=1
    )
    clean_z.insert(0, "league4", clean_raw["league4"])
    clean_z.insert(0, "LeagueIndex", clean_raw["LeagueIndex"])
    config.DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    clean_raw.to_csv(config.CLEAN_RAW, index=False)
    clean_z.to_csv(config.CLEAN_Z, index=False)
    pd.concat([drop_log, missing_log]).to_csv(config.CLEANING_LOG, index=False)
