"""All statistical tests and models. Every function returns a DataFrame or a
plain value. No plotting here, no printing, no file writing.

Reference values are from the pilot run. Reproduce them within rounding.
"""

import numpy as np
import pandas as pd
from scipy.stats import kruskal, norm, skew

from skillcraft import config
from skillcraft.preprocessing import yeo_johnson_standardize

# ---------------------------------------------------------------- Module 02: EDA


def no_imputation_z(df_raw: pd.DataFrame) -> pd.DataFrame:
    """Z-scores of the 15 behaviour and 3 background variables of the
    no-imputation file: scale by SD, Yeo-Johnson, standardize, each fitted on the
    observed values only. Missing values stay missing. Expected: |skew| < 1 for all.
    """
    behaviour = yeo_johnson_standardize(df_raw, config.BEHAVIOUR_VARS)
    background = yeo_johnson_standardize(df_raw, config.BACKGROUND_VARS)
    return pd.concat([behaviour, background], axis=1)


def variable_table(df_raw: pd.DataFrame, df_z: pd.DataFrame) -> pd.DataFrame:
    """Type, n, range, mean, SD, percent zeros, skew before and after transform.

    One row per behaviour and background variable; missing values are left out.
    Expected: behaviour variables with |skew| > 1 go from 11 to 0.
    """
    rows = []
    for var in config.BEHAVIOUR_VARS + config.BACKGROUND_VARS:
        values = df_raw[var].dropna()
        rows.append(
            {
                "variable": var,
                "type": "integer" if (values % 1 == 0).all() else "continuous",
                "n": len(values),
                "n_missing": df_raw[var].isna().sum(),
                "min": values.min(),
                "max": values.max(),
                "mean": values.mean(),
                "sd": values.std(),
                "percent_zero": (values == 0).mean() * 100,
                "skew_before": skew(values),
                "skew_after": skew(df_z[var].dropna()),
            }
        )
    return pd.DataFrame(rows).set_index("variable")


def top_correlations(df_z: pd.DataFrame, n_top: int = 6) -> pd.DataFrame:
    """The n_top pairs with the largest |Pearson r|, with n and a 95% Fisher z CI.

    Expected first pair: NumberOfPACs and ActionLatency, r about -0.87.
    """
    corr = df_z.corr()
    columns = list(corr.columns)
    z_crit = norm.ppf(0.975)
    rows = []
    for i, var_1 in enumerate(columns):
        for var_2 in columns[i + 1 :]:
            n = len(df_z[[var_1, var_2]].dropna())
            r = corr.loc[var_1, var_2]
            half_width = z_crit / np.sqrt(n - 3)
            rows.append(
                {
                    "var_1": var_1,
                    "var_2": var_2,
                    "r": r,
                    "n": n,
                    "ci_low": np.tanh(np.arctanh(r) - half_width),
                    "ci_high": np.tanh(np.arctanh(r) + half_width),
                }
            )
    table = pd.DataFrame(rows)
    order = table["r"].abs().sort_values(ascending=False).index
    return table.loc[order].head(n_top).reset_index(drop=True)


def league_names(league_index: pd.Series) -> pd.Series:
    """The 8 leagues as an ordered categorical with names from config.LEAGUE_LABELS.

    Expected sizes: 167 / 347 / 553 / 811 / 805 / 621 / 35 / 55.
    """
    names = pd.Categorical.from_codes(
        league_index - 1, categories=config.LEAGUE_LABELS, ordered=True
    )
    return pd.Series(names, index=league_index.index, name="league")


def league_differences(
    df_raw: pd.DataFrame, variables: list[str], groups: pd.Series
) -> pd.DataFrame:
    """Median per group, Kruskal-Wallis H, df, p and epsilon squared per variable.

    groups: league_group (7) or league_names (8). Rows with a missing value are left
    out. Expected with 7 groups: ActionLatency epsilon2 about 0.48.
    """
    rows = []
    for var in variables:
        data = pd.DataFrame({"value": df_raw[var], "group": groups}).dropna()
        by_group = data.groupby("group", observed=True)["value"]
        h, p = kruskal(*[values for _, values in by_group])
        row = by_group.median().to_dict()
        row.update(
            {
                "variable": var,
                "n": len(data),
                "H": h,
                "df": by_group.ngroups - 1,
                "p": p,
                "epsilon2": h / (len(data) - 1),
            }
        )
        rows.append(row)
    return pd.DataFrame(rows).set_index("variable")


# ------------------------------------------------ Module 03a: assumptions


def mardia_test(x: np.ndarray) -> dict:
    """Mardia skewness and kurtosis. Keys: skew_stat, skew_p, kurt_b2, kurt_z.

    Expected kurtosis z: about 315 raw, about 34 after transform.
    """
    raise NotImplementedError


def mahalanobis_outliers(x: np.ndarray, alpha: float = 0.001) -> pd.Series:
    """Squared Mahalanobis distance and a boolean outlier flag (chi-square cut-off).

    Expected: about 50 outliers (1.5 percent).
    """
    raise NotImplementedError


def box_m(groups: list[np.ndarray]) -> dict:
    """Box's M test. Keys: chi2, df, p. Expected: reject."""
    raise NotImplementedError


# ------------------------------------------------- Module 03b: Hotelling and MANOVA


def hotelling_one_sample(x: np.ndarray, mu0: np.ndarray) -> dict:
    """T2, F, p, Mahalanobis D. Keys: t2, f, p, d.

    Expected: random 300 rows vs the rest, p about 0.47.
    """
    raise NotImplementedError


def simultaneous_ci(x: np.ndarray, alpha: float = 0.05) -> pd.DataFrame:
    """T2-simultaneous and Bonferroni intervals for each variable."""
    raise NotImplementedError


def manova_table(df_z: pd.DataFrame) -> pd.DataFrame:
    """Wilks, Pillai, Hotelling-Lawley, Roy for the 7 league groups.

    Expected on the 15 variables: Wilks about 0.368, Pillai about 0.686.
    """
    raise NotImplementedError


def anova_eta2(df_z: pd.DataFrame) -> pd.DataFrame:
    """Univariate ANOVA per variable: F, p, eta2.

    Expected eta2: APM about 0.48, ActionLatency about 0.49, UniqueUnitsMade 0.02.
    """
    raise NotImplementedError


def pairwise_hotelling(df_z: pd.DataFrame) -> pd.DataFrame:
    """Two-sample T2 for all 21 pairs of league groups with Bonferroni flag."""
    raise NotImplementedError


# ------------------------------------------------ Module 04a: PCA and PCR


def pca_summary(df_z: pd.DataFrame) -> pd.DataFrame:
    """Eigenvalue, percent variance, cumulative percent per component.

    Expected: 4 components explain about 67 percent, PC1 about 35 percent.
    """
    raise NotImplementedError


def parallel_analysis(n: int, p: int, n_sim: int = 100) -> np.ndarray:
    """95th percentile of eigenvalues from random normal data."""
    raise NotImplementedError


def vif_table(df_z: pd.DataFrame) -> pd.DataFrame:
    """VIF per variable. Expected max about 32 (APM)."""
    raise NotImplementedError


def pcr_cv(df_z: pd.DataFrame, y: pd.Series, max_k: int = 15) -> pd.DataFrame:
    """10-fold CV R2 of principal component regression for k = 1..max_k.

    Expected: k=3 about 0.56, full OLS about 0.583.
    """
    raise NotImplementedError


# ------------------------------------------------ Module 04b: factor analysis


def kmo_bartlett(df_z: pd.DataFrame) -> dict:
    """Overall KMO, per-variable MSA, Bartlett chi2 and p.

    Expected: KMO about 0.70, ActionsInPAC MSA about 0.28.
    """
    raise NotImplementedError


def fit_factor_model(df_z: pd.DataFrame, n_factors: int, rotation: str) -> dict:
    """Loadings, communalities and factor correlations.

    rotation is 'varimax' or 'promax'. Expected: 3 factors, about 50 percent variance.
    """
    raise NotImplementedError


# ------------------------------------------------ Module 05a/05b: LDA and QDA


def cv_classifier(df_z: pd.DataFrame, model: str, priors: str) -> dict:
    """10-fold stratified CV. Keys: apparent_acc, cv_acc, balanced_acc, confusion.

    model is 'lda' or 'qda'; priors is 'proportional' or 'equal'.
    Expected on config.LEAGUE_VARS: baseline 23.9, LDA about 39.9, QDA about 37.6.
    """
    raise NotImplementedError


def within_k_accuracy(df_z: pd.DataFrame, k: int) -> float:
    """LDA on the 8 leagues: share of predictions within k leagues of the truth.

    Expected: exact about 40 percent, within 1 about 85 percent.
    """
    raise NotImplementedError


# ------------------------------------------------ Module 06: clustering


def kmeans_selection(df_z: pd.DataFrame, ks: range) -> pd.DataFrame:
    """Inertia, silhouette, Calinski-Harabasz, ARI vs the league groups for each k.

    Expected: silhouette about 0.20 at k=2, falling for larger k.
    """
    raise NotImplementedError


def ward_clustering(df_z: pd.DataFrame) -> dict:
    """Ward linkage matrix and cophenetic correlation (expected about 0.41)."""
    raise NotImplementedError


def cluster_profile(df_raw: pd.DataFrame, labels: np.ndarray) -> pd.DataFrame:
    """Mean of key variables per cluster in original units."""
    raise NotImplementedError


def cluster_stability(df_z: pd.DataFrame, k: int, n_rep: int = 20) -> float:
    """Mean ARI between fits on two random 80 percent subsamples.

    Expected about 0.97 at k=2.
    """
    raise NotImplementedError


# ------------------------------------------------ Module 07: canonical correlation


def prepare_cca_input(df_raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Leagues 1-7, background_imputed false (module 01 already set TotalHours
    > 8,760 and HoursPerWeek > 100 to missing), then transform.
    Returns (X behaviour, Y background). Expected n = 3,327. Log the row counts.
    """
    raise NotImplementedError


def run_cca(x: pd.DataFrame, y: pd.DataFrame) -> dict:
    """Canonical correlations, sequential Wilks tests, loadings, redundancy.

    Expected first canonical correlation about 0.47.
    """
    raise NotImplementedError
