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
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import PowerTransformer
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


def pca_kmo(x: pd.DataFrame) -> float:
    """Overall KMO from the squared correlations and partial correlations of the inputs."""
    corr = x.corr().to_numpy()
    precision = np.linalg.inv(corr)
    scale = np.sqrt(np.diag(precision))
    partial = -precision / np.outer(scale, scale)
    pairs = np.triu_indices(len(corr), k=1)
    ordinary = np.sum(corr[pairs] ** 2)
    return float(ordinary / (ordinary + np.sum(partial[pairs] ** 2)))


def pca_curvature(x: pd.DataFrame) -> pd.DataFrame:
    """Compare straight and quadratic fits for each pair, in both directions."""
    rows = []
    for first, second in combinations(x.columns, 2):
        u, v = x[first].to_numpy(), x[second].to_numpy()
        line = np.corrcoef(u, v)[0, 1] ** 2
        curves = []
        for predictor, response in ((u, v), (v, u)):
            fit = np.polynomial.Polynomial.fit(predictor, response, 2)
            error = np.sum((response - fit(predictor)) ** 2)
            total = np.sum((response - response.mean()) ** 2)
            curves.append(1 - error / total)
        rows.append((first, second, line, *curves))
    return pd.DataFrame(rows, columns=["x", "y", "line", "quadratic", "reverse_quadratic"])


def shuffled_parallel_analysis(x: pd.DataFrame, n_sim: int = 2000) -> np.ndarray:
    """95th percentiles by rank after independently shuffling each measurement."""
    rng = np.random.default_rng(config.SEED)
    values = x.to_numpy()
    eigenvalues = np.empty((n_sim, x.shape[1]))
    for i in range(n_sim):
        shuffled = rng.permuted(values, axis=0)
        eigenvalues[i] = np.linalg.eigvalsh(np.corrcoef(shuffled.T))[::-1]
    return np.percentile(eigenvalues, 95, axis=0)


def bootstrap_pca_axes(
    df_z: pd.DataFrame, reference: pd.DataFrame, n_boot: int = 2000
) -> pd.DataFrame:
    """Compare same-rank unit axes after resampling transformed fruit within cultivar."""
    rng = np.random.default_rng(config.SEED)
    groups = list(df_z.groupby(config.GROUP).indices.values())
    values = df_z[config.PREDICTORS].to_numpy()
    weights = reference.loc[config.PREDICTORS].to_numpy()
    similarities = np.empty((n_boot, weights.shape[1]))
    for i in range(n_boot):
        rows = np.concatenate([rng.choice(g, size=len(g)) for g in groups])
        # Correlation PCA re-standardizes each draw. eigh orders axes by increasing variance.
        _, vectors = np.linalg.eigh(np.corrcoef(values[rows].T))
        axes = vectors[:, ::-1][:, :weights.shape[1]]
        similarities[i] = np.abs((weights * axes).sum(axis=0))
    return pd.DataFrame(similarities, columns=reference.columns)


def pca_summary(df_z: pd.DataFrame) -> pd.DataFrame:
    """Variance retained and lost when reconstructing P13 from the first k components."""
    corr = df_z[config.PREDICTORS].corr()
    eigenvalues = np.linalg.eigvalsh(corr)[::-1]
    percent = 100 * eigenvalues / eigenvalues.sum()
    cumulative = percent.cumsum()
    return pd.DataFrame(
        {
            "eigenvalue": eigenvalues,
            "variance_pct": percent,
            "cumulative_pct": cumulative,
            "lost_pct": 100 - cumulative,
        },
        index=pd.RangeIndex(1, len(eigenvalues) + 1, name="PC"),
    )


def pca_coordinates(df_z: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return fruit scores, component coefficients and variable–score correlations."""
    x = df_z[config.PREDICTORS]
    # Sample standard deviations make the sample covariance exactly the correlation matrix.
    z = (x - x.mean()) / x.std()
    fit = PCA(svd_solver="full").fit(z)
    names = [f"PC{i + 1}" for i in range(fit.n_components_)]
    scores = pd.DataFrame(fit.transform(z), columns=names, index=x.index)
    coefficients = pd.DataFrame(fit.components_.T, index=x.columns, columns=names)
    loadings = coefficients * np.sqrt(fit.explained_variance_)
    return scores, coefficients, loadings


def reconstruct_width(
    width_px: pd.Series, scores: pd.DataFrame, coefficients: pd.DataFrame
) -> pd.DataFrame:
    """Recover width in pixels from each successive set of PCs on the same fruit."""
    if not width_px.index.equals(scores.index):
        raise ValueError("Width and scores must refer to the same rows in the same order.")
    # Recover the one-column transformation from module 01 for the inverse mapping.
    transform = PowerTransformer(method="yeo-johnson")
    width_z = transform.fit_transform(width_px.to_frame()).ravel()
    contributions = scores.mul(coefficients.loc["MINOR_AXIS"], axis="columns")
    recovered_z = contributions.cumsum(axis=1) * width_z.std(ddof=1) + width_z.mean()
    pixels = transform.inverse_transform(recovered_z.to_numpy().reshape(-1, 1))
    return pd.DataFrame(
        pixels.reshape(scores.shape),
        index=scores.index,
        columns=pd.RangeIndex(1, scores.shape[1] + 1, name="PCs kept"),
    )


def parallel_analysis(n: int, p: int, n_sim: int = 200) -> np.ndarray:
    """Rank-specific 95th percentiles for p independent normal variables on n rows."""
    rng = np.random.default_rng(config.SEED)
    eigenvalues = np.empty((n_sim, p))
    for i in range(n_sim):
        simulated = rng.standard_normal((n, p))
        corr = np.corrcoef(simulated, rowvar=False)
        eigenvalues[i] = np.linalg.eigvalsh(corr)[::-1]
    return np.percentile(eigenvalues, 95, axis=0)


def vif_table(df: pd.DataFrame) -> pd.DataFrame:
    """Measure how closely each predictor can be reconstructed from the other twelve."""
    _, _, vif = eda_collinearity(df[config.PREDICTORS])
    return vif.to_frame()


def _pcr_path(
    x_train: pd.DataFrame, y_train: pd.Series, x_test: pd.DataFrame, max_k: int
) -> pd.DataFrame:
    """Fit the transform and axes once per training split, then regress on each prefix."""
    transform = PowerTransformer(method="yeo-johnson")
    z_train = transform.fit_transform(x_train)
    z_test = transform.transform(x_test)
    pca = PCA(n_components=max_k, svd_solver="full")
    train_scores = pca.fit_transform(z_train)
    test_scores = pca.transform(z_test)
    predictions = pd.DataFrame(index=x_test.index)
    for k in range(1, max_k + 1):
        model = LinearRegression().fit(train_scores[:, :k], y_train)
        predictions[f"PCR {k}"] = model.predict(test_scores[:, :k])
    predictions["Transformed OLS"] = LinearRegression().fit(z_train, y_train).predict(z_test)
    return predictions


def _pcr_select_k(x: pd.DataFrame, y: pd.Series, groups: pd.Series, max_k: int) -> int:
    """Choose the smallest k attaining the lowest pooled inner validation RMSE."""
    inner = StratifiedKFold(n_splits=5, shuffle=True, random_state=config.SEED)
    squared_error = np.zeros(max_k)
    for train, valid in inner.split(x, groups):
        out = _pcr_path(x.iloc[train], y.iloc[train], x.iloc[valid], max_k)
        errors = out.iloc[:, :max_k].sub(y.iloc[valid], axis="index")
        squared_error += errors.pow(2).sum().to_numpy()
    # The denominator and square root are common to all k and preserve the ranking.
    return int(squared_error.argmin() + 1)


def pcr_predictions(df: pd.DataFrame, y: pd.Series, max_k: int = 13) -> pd.DataFrame:
    """One held-out length per fruit and method, using identical outer folds."""
    x = df[config.PREDICTORS]
    groups = df[config.GROUP]
    if not df.index.is_unique or not df.index.equals(y.index):
        raise ValueError("Match predictors and length by unique row index before validation.")
    if not isinstance(max_k, int) or not 1 <= max_k <= x.shape[1]:
        raise ValueError("max_k must be between 1 and the number of predictors.")
    if groups.isna().any() or groups.value_counts().min() < 7:
        raise ValueError("Nested five-fold validation needs at least seven fruits per cultivar.")
    outer = StratifiedKFold(n_splits=5, shuffle=True, random_state=config.SEED)
    parts = []
    for fold, (train, test) in enumerate(outer.split(x, groups), start=1):
        x_train, x_test = x.iloc[train], x.iloc[test]
        y_train = y.iloc[train]
        k = _pcr_select_k(x_train, y_train, groups.iloc[train], max_k)
        out = _pcr_path(x_train, y_train, x_test, max_k)
        out["Selected PCR"] = out[f"PCR {k}"]
        out["Raw OLS"] = LinearRegression().fit(x_train, y_train).predict(x_test)
        width = ["MINOR_AXIS"]
        out["Width only"] = LinearRegression().fit(x_train[width], y_train).predict(x_test[width])
        out["Training mean"] = y_train.mean()
        out["fold"], out["selected_k"], out["observed"] = fold, k, y.iloc[test]
        parts.append(out)
    return pd.concat(parts).loc[df.index]


def pcr_scores(predictions: pd.DataFrame) -> pd.DataFrame:
    """Pool out-of-fold errors in pixels, retaining the mean fold RMSE for comparison."""
    y = predictions["observed"]
    errors = predictions.drop(columns=["fold", "selected_k", "observed"]).sub(y, axis=0)
    squared = errors.pow(2)
    return pd.DataFrame({
        "RMSE": np.sqrt(squared.mean()),
        "MAE": errors.abs().mean(),
        "R2": 1 - squared.sum() / (y - y.mean()).pow(2).sum(),
        "Mean fold RMSE": np.sqrt(squared.groupby(predictions["fold"]).mean()).mean(),
    })


def pcr_cv(df: pd.DataFrame, y: pd.Series, max_k: int = 13) -> pd.DataFrame:
    """Compare PCR with training-only selection and regression baselines on five folds."""
    return pcr_scores(pcr_predictions(df, y, max_k))


def pcr_by_cultivar(predictions: pd.DataFrame, cultivars: pd.Series) -> pd.DataFrame:
    """Summarize held-out errors in pixels. Positive mean error means underprediction."""
    if not predictions.index.equals(cultivars.index) or cultivars.isna().any():
        raise ValueError("Match each held-out prediction to its cultivar before grouping.")
    methods = ["Width only", "Raw OLS", "PCR 4", "Selected PCR"]
    errors = predictions[methods].rsub(predictions["observed"], axis="index")
    rmse = np.sqrt(errors.pow(2).groupby(cultivars).mean()).add_suffix(" RMSE")
    signed = errors[["Width only", "Selected PCR"]].groupby(cultivars).mean()
    return pd.concat([cultivars.value_counts().rename("n"), rmse,
                      signed.add_suffix(" mean error")], axis=1).sort_index()


def pcr_cultivar_baselines(predictions: pd.DataFrame, df: pd.DataFrame) -> pd.DataFrame:
    """Held-out errors of least squares with and without the cultivar name, on the folds stored in predictions."""
    if not predictions.index.equals(df.index):
        raise ValueError("Match each held-out prediction to its fruit before refitting.")
    y = df[config.PCR_TARGET]
    cultivar = pd.get_dummies(df[config.GROUP], dtype=float)
    inputs = {
        "Cultivar only": cultivar,
        "Cultivar + width": cultivar.join(df[["MINOR_AXIS"]]),
        "Cultivar + width + colour": cultivar.join(df[config.PREDICTORS]),
    }
    out = predictions[["observed", "fold", "selected_k", "Width only", "Raw OLS"]].copy()
    for name, x in inputs.items():
        for fold in out["fold"].unique():
            test = out["fold"] == fold
            out.loc[test, name] = LinearRegression().fit(x[~test], y[~test]).predict(x[test])
    scores = pcr_scores(out).rename(index={"Width only": "Width", "Raw OLS": "Width + colour"})
    return scores.loc[["Width", "Width + colour", *inputs]]


COLOUR_GROUPS = {name: [f"{stem}{channel}" for channel in ("RR", "RG", "RB")] for name, stem in
                 (("Level", "Mean"), ("Spread", "StdDev"), ("Skewness", "Skew"), ("Kurtosis", "Kurtosis"))}


def pcr_colour_groups(predictions: pd.DataFrame, df: pd.DataFrame) -> pd.DataFrame:
    """Held-out RMSE in pixels when one colour group joins width, without and with the cultivar, on the stored folds."""
    if not predictions.index.equals(df.index):
        raise ValueError("Match each held-out prediction to its fruit before refitting.")
    y = df[config.PCR_TARGET]
    cultivar = pd.get_dummies(df[config.GROUP], dtype=float)
    rows = {}
    for name, columns in {"Width only": [], **COLOUR_GROUPS}.items():
        x = df[["MINOR_AXIS", *columns]]
        rows[name] = {}
        for label, inputs in (("Width + group", x), ("Cultivar + width + group", cultivar.join(x))):
            out = np.empty(len(df))
            for fold in predictions["fold"].unique():
                test = (predictions["fold"] == fold).to_numpy()
                out[test] = LinearRegression().fit(inputs[~test], y[~test]).predict(inputs[test])
            rows[name][label] = np.sqrt(np.mean((out - y) ** 2))
    return pd.DataFrame(rows).T


def mean_region_ellipse(x: pd.DataFrame, pair: list[str], alpha: float = 0.05, points: int = 200) -> pd.DataFrame:
    """Outline of the shadow, on two variables, of the T2 confidence region for the whole mean vector (all columns
    of x). A claimed pair of means outside it is rejected by the one-sample T2 test at level alpha. Its widest
    extent in each direction equals the T2 simultaneous interval."""
    n, p = x.shape
    c2 = p * (n - 1) / (n - p) * stats.f.ppf(1 - alpha, p, n - p)
    values, vectors = np.linalg.eigh(x[pair].cov().to_numpy() / n)
    angle = np.linspace(0, 2 * np.pi, points)
    circle = np.stack([np.cos(angle), np.sin(angle)])
    outline = x[pair].mean().to_numpy()[:, None] + np.sqrt(c2) * (vectors * np.sqrt(values)) @ circle
    return pd.DataFrame(outline.T, columns=pair)


def mean_difference_intervals(x: pd.DataFrame, y: pd.DataFrame, cutoff: float) -> pd.DataFrame:
    """Simultaneous intervals for the difference of two mean vectors, each group keeping its own spread.
    cutoff is the 95% point of the separate-covariance T2 (boot_cutoff_95 of hotelling_two_sample)."""
    diff = x.mean() - y.mean()
    half = np.sqrt(cutoff * (x.var() / len(x) + y.var() / len(y)))
    return pd.DataFrame({"difference": diff, "low": diff - half, "high": diff + half})
