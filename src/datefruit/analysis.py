"""Statistical functions for modules 02 to 04a. Stubs: each owner writes their own.

Reference values in the docstrings are from the first pilot run (Claude, 2026-12-06). They are only a
check for your own result; a mismatch means a mistake or a different choice, so find out which.
No plotting, printing or file writing here.
"""

from itertools import combinations

import numpy as np
import pandas as pd
from scipy import stats
from scipy.spatial.distance import pdist
from statsmodels.multivariate.manova import MANOVA
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.multivariate import test_cov_oneway
from statsmodels.stats.oneway import anova_oneway

from datefruit import config


def eda_variable_summary(raw: pd.DataFrame, standardized: pd.DataFrame) -> pd.DataFrame:
    """Describe the variables and compare skewness before and after transformation."""
    numeric = raw[[*config.PREDICTORS, config.PCR_TARGET, config.DISCRETE]]
    summary = numeric.agg(["min", "max", "mean", "std", "skew"]).T
    summary = summary.rename(columns={"skew": "Raw skew", "std": "SD"})
    summary["Transformed skew"] = standardized[config.PREDICTORS].skew()
    summary.insert(0, "Type", "Continuous")
    summary.loc[config.DISCRETE, "Type"] = "Discrete"
    summary.loc[config.GROUP, "Type"] = "Categorical"
    summary["Distinct values"] = raw[summary.index].nunique()
    descriptions = {
        "MINOR_AXIS": "Fruit width, measured along the short axis of the fitted ellipse (pixels).",
        config.PCR_TARGET: "Fruit length, measured along the long axis of the fitted ellipse (pixels).",
        config.DISCRETE: "Number of pixels inside the fruit outline.",
        config.GROUP: "Cultivar label assigned to the fruit.",
    }
    for channel in ("RR", "RG", "RB"):
        descriptions[f"Mean{channel}"] = f"Average pixel intensity in the {channel} channel."
        descriptions[f"StdDev{channel}"] = f"Spread of pixel intensities in the {channel} channel."
        descriptions[f"Skew{channel}"] = f"Asymmetry of pixel intensities in the {channel} channel."
        descriptions[f"Kurtosis{channel}"] = (
            f"Weight of extreme pixel intensities in the {channel} channel."
        )
    summary.insert(1, "What it measures", summary.index.map(descriptions))
    return summary


def eda_collinearity(
    predictors: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.Series, pd.Series]:
    """Return Pearson correlations, ranked distinct pairs and centred VIFs."""
    correlation = predictors.corr()
    upper = np.triu(np.ones(correlation.shape, dtype=bool), k=1)
    pairs = correlation.where(upper).stack().dropna()
    pairs = pairs.sort_values(key=lambda values: values.abs(), ascending=False).rename("Pearson r")
    vif = pd.Series(np.linalg.inv(correlation).diagonal(), index=correlation.index, name="VIF")
    return correlation, pairs, vif.sort_values(ascending=False)


def eda_cultivar_correlations(raw: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Return raw Pearson matrices for length and the predictors, pooled and by cultivar."""
    columns = [config.PCR_TARGET, *config.PREDICTORS]
    matrices = {"All fruit": raw[columns].corr()}
    matrices.update({
        cultivar: subset[columns].corr() for cultivar, subset in raw.groupby(config.GROUP)
    })
    return matrices


def eda_width_fitted_length(raw: pd.DataFrame) -> pd.Series:
    """Fit a pooled width-only line for exploratory residual diagnostics."""
    width = raw["MINOR_AXIS"]
    fit = stats.linregress(width, raw[config.PCR_TARGET])
    return (fit.intercept + fit.slope * width).rename("Fitted length (px)")


def eda_width_adjusted_correlations(correlations: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Return partial Pearson correlations of length and colour, controlling for width."""
    width = "MINOR_AXIS"
    target = config.PCR_TARGET
    colours = [column for column in config.PREDICTORS if column != width]
    adjusted = {}
    for group, matrix in correlations.items():
        width_colour = matrix.loc[colours, width]
        width_length = matrix.loc[width, target]
        numerator = matrix.loc[colours, target] - width_colour * width_length
        variance = (1 - width_colour ** 2) * (1 - width_length ** 2)
        adjusted[group] = numerator / np.sqrt(variance.where(variance > 0))
    return pd.DataFrame(adjusted).T


# ---- Module 03a: assumptions ---------------------------------------------------------------------


def univariate_normality(predictors: pd.DataFrame) -> pd.DataFrame:
    """Return Shapiro-Wilk and shape diagnostics for a single sample."""
    shapiro = stats.shapiro(predictors.to_numpy(), axis=0)
    return pd.DataFrame({
        "W": shapiro.statistic,
        "Shapiro p": shapiro.pvalue,
        "Skewness": predictors.skew(),
        "Excess kurtosis": predictors.kurt(),
    }).rename_axis("Variable")


def _whiten(x: np.ndarray, ddof: int) -> np.ndarray:
    """Centre rows and give their covariance an identity matrix."""
    centered = x - x.mean(axis=0)
    lower = np.linalg.cholesky(np.atleast_2d(np.cov(x, rowvar=False, ddof=ddof)))
    return np.linalg.solve(lower, centered.T).T


def mahalanobis_distances(x: np.ndarray) -> np.ndarray:
    """Return squared distances from the sample centre using sample covariance."""
    return np.sum(_whiten(x, ddof=1) ** 2, axis=1)


def mardia_test(x: np.ndarray) -> dict[str, float]:
    """Return Mardia's skewness chi-square and kurtosis z tests."""
    n, p = x.shape
    whitened = _whiten(x, ddof=0)
    inner_products = whitened @ whitened.T
    skew_stat = n / 6 * np.mean(inner_products ** 3)
    skew_df = p * (p + 1) * (p + 2) // 6
    kurt_b2 = np.mean(inner_products.diagonal() ** 2)
    expected_kurt = p * (p + 2)
    kurt_z = (kurt_b2 - expected_kurt) / np.sqrt(8 * expected_kurt / n)
    return {
        "skew_stat": skew_stat,
        "skew_p": stats.chi2.sf(skew_stat, skew_df),
        "kurt_b2": kurt_b2,
        "kurt_z": kurt_z,
        "kurt_p": 2 * stats.norm.sf(abs(kurt_z)),
    }


def henze_zirkler_test(x: np.ndarray) -> dict[str, float]:
    """Return the Henze-Zirkler statistic and its lognormal tail probability."""
    n, p = x.shape
    whitened = _whiten(x, ddof=0)
    d2 = np.sum(whitened ** 2, axis=1)
    pair_d2 = pdist(whitened, metric="sqeuclidean")
    beta = (n * (2 * p + 1) / 4) ** (1 / (p + 4)) / np.sqrt(2)
    b2 = beta ** 2
    pair_term = (n + 2 * np.exp(-b2 * pair_d2 / 2).sum()) / n ** 2
    centre_term = np.exp(-b2 * d2 / (2 * (1 + b2))).mean()
    hz = n * (
        pair_term - 2 * (1 + b2) ** (-p / 2) * centre_term + (1 + 2 * b2) ** (-p / 2)
    )

    # Moments under the normal null, used to fit a lognormal reference.
    a = 1 + 2 * b2
    w = (1 + b2) * (1 + 3 * b2)
    mu = 1 - a ** (-p / 2) * (1 + p * b2 / a + p * (p + 2) * b2 ** 2 / (2 * a ** 2))
    a_term = 1 + 2 * p * b2 ** 2 / a ** 2 + 3 * p * (p + 2) * b2 ** 4 / (4 * a ** 4)
    w_term = 1 + 3 * p * b2 ** 2 / (2 * w) + p * (p + 2) * b2 ** 4 / (2 * w ** 2)
    variance = 2 * (1 + 4 * b2) ** (-p / 2) + 2 * a ** (-p) * a_term - 4 * w ** (-p / 2) * w_term
    log_var = np.log1p(variance / mu ** 2)
    hz_p = stats.lognorm.sf(hz, np.sqrt(log_var), scale=mu * np.exp(-log_var / 2))
    return {"hz": hz, "hz_p": hz_p}


def box_m(groups: list[np.ndarray]) -> dict[str, float]:
    """Return Box's M and its corrected chi-square statistic."""
    covariances = [np.atleast_2d(np.cov(group, rowvar=False)) for group in groups]
    result = test_cov_oneway(covariances, [len(group) for group in groups])
    return {
        "m": result.statistic_base,
        "chi2": result.statistic_chi2,
        "df": int(result.df_chi2),
        "p": result.pvalue_chi2,
    }


def levene_by_variable(df: pd.DataFrame, cols: list[str], group: str) -> pd.DataFrame:
    """Return median-centred Levene tests and the largest-to-smallest SD ratios."""
    groups = [subset[cols].to_numpy() for _, subset in df.groupby(group)]
    levene = stats.levene(*groups, center="median", axis=0)
    group_sd = df.groupby(group)[cols].std()
    return pd.DataFrame({
        "F": levene.statistic,
        "Levene p": levene.pvalue,
        "Holm p": multipletests(levene.pvalue, method="holm")[1],
        "Max/min SD": group_sd.max() / group_sd.min(),
    }).rename_axis("Variable")


# ---- Module 03b: mean vectors and MANOVA ----------------------------------------------------------


def hotelling_one_sample(x: np.ndarray, mu0: np.ndarray) -> dict:
    """T2, F, p. mu0 must be a fixed reference, never a mean estimated from data (that rejects far too often).
    Module 03b reports simultaneous_ci instead."""
    raise NotImplementedError


def wald_statistic(groups: list[np.ndarray]) -> float:
    """Separate-covariance Wald statistic: distance of each group mean from a weighted common mean, weighted by the
    inverse of that group's own mean covariance S_i / n_i. With two groups it is the separate-covariance T2."""
    means = [g.mean(axis=0) for g in groups]
    weights = [len(g) * np.linalg.inv(np.atleast_2d(np.cov(g, rowvar=False))) for g in groups]
    common = np.linalg.solve(sum(weights), sum(w @ m for w, m in zip(weights, means)))
    return float(sum((m - common) @ w @ (m - common) for w, m in zip(weights, means)))


def null_bootstrap(groups: list[np.ndarray], n_boot: int = 2000) -> dict:
    """Bootstrap p-value of wald_statistic. Every group is shifted to mean zero (so H0 is true) and resampled within
    itself, which keeps its own spread. Keys: statistic, boot_cutoff_95, p_boot (never below 1 / (n_boot + 1))."""
    observed = wald_statistic(groups)
    centred = [g - g.mean(axis=0) for g in groups]
    rng = np.random.default_rng(config.SEED)
    simulated = np.array([wald_statistic([g[rng.integers(0, len(g), len(g))] for g in centred]) for _ in range(n_boot)])
    return {"statistic": observed, "boot_cutoff_95": float(np.quantile(simulated, 0.95)),
            "p_boot": float((1 + (simulated >= observed).sum()) / (n_boot + 1))}


def hotelling_two_sample(x: np.ndarray, y: np.ndarray, n_boot: int = 2000) -> dict:
    """Separate-covariance T2 with null-centred bootstrap p (permutation is invalid when covariances differ), plus the
    classical pooled T2 with its F p-value and the Mahalanobis distance D between the two means."""
    x, y = np.asarray(x), np.asarray(y)
    n1, n2, p = len(x), len(y), x.shape[1]
    d = x.mean(axis=0) - y.mean(axis=0)
    pooled = ((n1 - 1) * np.cov(x, rowvar=False) + (n2 - 1) * np.cov(y, rowvar=False)) / (n1 + n2 - 2)
    d2 = float(d @ np.linalg.solve(np.atleast_2d(pooled), d))
    t2_pooled = n1 * n2 / (n1 + n2) * d2
    f_value = t2_pooled * (n1 + n2 - p - 1) / ((n1 + n2 - 2) * p)
    boot = null_bootstrap([x, y], n_boot)
    return {"n1": n1, "n2": n2, "t2_separate": boot["statistic"], "boot_cutoff_95": boot["boot_cutoff_95"],
            "p_boot": boot["p_boot"], "t2_pooled": t2_pooled, "p_pooled": float(stats.f.sf(f_value, p, n1 + n2 - p - 1)),
            "mahalanobis_d": float(np.sqrt(d2))}


def pairwise_tests(df_z: pd.DataFrame, n_boot: int = 2000) -> pd.DataFrame:
    """hotelling_two_sample for every pair of cultivars, bootstrap p-values Holm-adjusted over all pairs."""
    groups = {name: g[config.PREDICTORS].to_numpy() for name, g in df_z.groupby(config.GROUP)}
    rows = []
    for a, b in combinations(groups, 2):
        r = hotelling_two_sample(groups[a], groups[b], n_boot)
        rows.append({"cultivar_a": a.title(), "cultivar_b": b.title(), "t2_separate": r["t2_separate"],
                     "mahalanobis_d": r["mahalanobis_d"], "p_boot": r["p_boot"]})
    out = pd.DataFrame(rows)
    out["p_holm"] = multipletests(out["p_boot"], method="holm")[1]
    return out.sort_values("mahalanobis_d").reset_index(drop=True)


def simultaneous_ci(x: pd.DataFrame, alpha: float = 0.05, n_boot: int = 2000) -> pd.DataFrame:
    """Confidence intervals for a mean vector, one row per variable, all holding together with level 1 - alpha:
    T2-simultaneous (t2_), Bonferroni (bonf_), and a bootstrap check at the Bonferroni level (boot_)."""
    n, p = x.shape
    mean, se = x.mean(), x.sem()
    t2 = np.sqrt(p * (n - 1) / (n - p) * stats.f.ppf(1 - alpha, p, n - p))
    bonf = stats.t.ppf(1 - alpha / (2 * p), n - 1)
    rng = np.random.default_rng(config.SEED)
    boot = np.array([x.to_numpy()[rng.integers(0, n, n)].mean(axis=0) for _ in range(n_boot)])
    low, high = np.quantile(boot, [alpha / (2 * p), 1 - alpha / (2 * p)], axis=0)
    return pd.DataFrame({"mean": mean, "t2_low": mean - t2 * se, "t2_high": mean + t2 * se,
                         "bonf_low": mean - bonf * se, "bonf_high": mean + bonf * se,
                         "boot_low": low, "boot_high": high})


def assumption_summary(df_raw: pd.DataFrame, df_z: pd.DataFrame) -> pd.DataFrame:
    """Module 03b: every assumption behind steps 1 to 5, the check used and its result, one row each.
    Step 1 uses the raw scale (3 variables, DOKOL); steps 3 to 5 use the transformed scale (13 variables)."""
    group, p13 = config.GROUP, config.PREDICTORS
    dokol_raw = df_raw.loc[df_raw[group] == "DOKOL", config.ONE_SAMPLE_VARS].to_numpy()
    cultivars = {name: g[p13].to_numpy() for name, g in df_z.groupby(group)}
    two = [cultivars[name] for name in config.TWO_SAMPLE_GROUPS]
    sizes = {name.title(): len(x) for name, x in cultivars.items()}
    smallest = min(sizes, key=sizes.get)

    shapiro = stats.shapiro(dokol_raw, axis=0).pvalue
    hz_dokol = henze_zirkler_test(dokol_raw)["hz_p"]
    hz_two = [henze_zirkler_test(x)["hz_p"] for x in two]
    hz_all = [henze_zirkler_test(x)["hz_p"] for x in cultivars.values()]
    box_two, box_all = box_m(two), box_m(list(cultivars.values()))
    levene = levene_by_variable(df_z, p13, group)
    condition = [np.linalg.cond(np.cov(x, rowvar=False)) for x in cultivars.values()]

    def p_text(p: float) -> str:
        return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"

    rows = [
        ("Fruit are independent", "all steps", "cannot be tested: no tree or batch identifier", "assumed"),
        ("Enough fruit for the number of variables", "all steps", "fruit per cultivar against variables",
         f"Dokol {len(dokol_raw)} for 3 (step 1); smallest cultivar {smallest} {sizes[smallest]} for 13"),
        ("Normality, Dokol, 3 raw variables", "step 1", "Shapiro-Wilk per variable; Henze-Zirkler jointly",
         f"Shapiro rejects {int((shapiro < 0.05).sum())} of 3; Henze-Zirkler {p_text(hz_dokol)}"),
        ("Normality, Dokol and Safavi, 13 variables", "step 3", "Henze-Zirkler in each cultivar",
         f"Dokol {p_text(hz_two[0])}; Safavi {p_text(hz_two[1])}"),
        ("Normality, all 7 cultivars, 13 variables", "steps 4 and 5", "Henze-Zirkler in each cultivar",
         f"rejects in {sum(p < 0.05 for p in hz_all)} of 7"),
        ("Equal covariance, Dokol and Safavi", "step 3", "Box's M, two cultivars",
         f"corrected chi2 {box_two['chi2']:.2f}, {box_two['df']} df, {p_text(box_two['p'])}"),
        ("Equal covariance, all 7 cultivars", "steps 4 and 5", "Box's M; Levene per variable (Holm)",
         f"corrected chi2 {box_all['chi2']:.2f}, {box_all['df']} df, {p_text(box_all['p'])}; "
         f"Levene rejects {int((levene['Holm p'] < 0.05).sum())} of 13"),
        ("Covariance matrices can be inverted", "steps 3 to 5", "condition number in each cultivar",
         f"{min(condition):.0f} to {max(condition):.0f}"),
    ]
    return pd.DataFrame(rows, columns=["Assumption", "Needed for", "Check", "Result"])


def clt_check(df_z: pd.DataFrame, cultivar: str, n_boot: int = 2000) -> pd.DataFrame:
    """Module 03b: does the central limit theorem work for one cultivar? Resample its fruit n_boot times and compare
    the shape of single fruit with the shape of the resampled means, one row per predictor. Means close to normal
    have skewness and excess kurtosis near 0."""
    x = df_z.loc[df_z[config.GROUP] == cultivar, config.PREDICTORS]
    rng = np.random.default_rng(config.SEED)
    n = len(x)
    means = pd.DataFrame([x.to_numpy()[rng.integers(0, n, n)].mean(axis=0) for _ in range(n_boot)], columns=x.columns)
    return pd.DataFrame({
        "fruit skewness": x.skew(), "means skewness": means.skew(),
        "fruit excess kurtosis": x.kurt(), "means excess kurtosis": means.kurt(),
    }).rename_axis(f"{cultivar.title()} (n = {n})")


def manova_table(df_z: pd.DataFrame) -> pd.DataFrame:
    """Wilks, Pillai, Hotelling-Lawley, Roy for the 7 cultivars.
    Pilot: Wilks 0.001632, Pillai 2.9588, Hotelling-Lawley 21.9728, Roy 10.5903."""
    fit = MANOVA.from_formula(f"{' + '.join(config.PREDICTORS)} ~ {config.GROUP}", data=df_z)
    return fit.mv_test().results[config.GROUP]["stat"].astype(float)


def bootstrap_wald(df_z: pd.DataFrame, n_boot: int = 2000) -> dict:
    """Separate-covariance Wald statistic for the 7 cultivars; p from a bootstrap with every group shifted to a
    common mean. Expected: about 31,096, bootstrap 95% cutoff about 124."""
    return null_bootstrap([g[config.PREDICTORS].to_numpy() for _, g in df_z.groupby(config.GROUP)], n_boot)


def anova_eta2(df_z: pd.DataFrame) -> pd.DataFrame:
    """Welch ANOVA per variable (Holm-adjusted p) and eta2. Expected eta2: MINOR_AXIS 0.888, MeanRR 0.772, KurtosisRG 0.757, StdDevRG 0.406."""
    rows = {}
    for col in config.PREDICTORS:
        groups = [g[col].to_numpy() for _, g in df_z.groupby(config.GROUP)]
        welch = anova_oneway(groups, use_var="unequal")
        mean = df_z[col].mean()
        between = sum(len(g) * (g.mean() - mean) ** 2 for g in groups)
        rows[col] = {"welch_F": welch.statistic, "p": welch.pvalue, "eta2": between / ((df_z[col] - mean) ** 2).sum()}
    out = pd.DataFrame.from_dict(rows, orient="index")
    out["p_holm"] = multipletests(out["p"], method="holm")[1]
    return out.sort_values("eta2", ascending=False)


# ---- Module 04a: PCA and PCR ----------------------------------------------------------------------


def pca_summary(df_z: pd.DataFrame) -> pd.DataFrame:
    """Eigenvalues, percent variance, cumulative. Pilot: 8.474, 1.717, 1.087; cumulative 65.2, 78.4, 86.8 percent."""
    raise NotImplementedError


def parallel_analysis(n: int, p: int, n_sim: int = 200) -> np.ndarray:
    """95th percentile of eigenvalues from random normal data. Pilot: keeps 2 components."""
    raise NotImplementedError


def vif_table(df: pd.DataFrame) -> pd.DataFrame:
    """VIF per variable. Pilot: MeanRR 47.8, MeanRG 41.9, SkewRG 40.7."""
    raise NotImplementedError


def pcr_cv(df: pd.DataFrame, y: pd.Series, max_k: int = 13) -> pd.DataFrame:
    """5-fold CV (stratified by cultivar) RMSE and R2 for k = 1..max_k; transform and PCA refitted in each training fold.
    k = 13 equals OLS on the transformed predictors (RMSE about 64.6 px); OLS on raw 67.3; MINOR_AXIS alone 95.0."""
    raise NotImplementedError
