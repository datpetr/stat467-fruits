"""Statistical functions for modules 02 to 07. Stubs: each owner writes their own.

Reference values in the docstrings are from the first pilot run (Claude, 2026-12-06). They are only a
check for your own result; a mismatch means a mistake or a different choice, so find out which.
No plotting, printing or file writing here.
"""

from itertools import combinations

import numpy as np
import pandas as pd
from scipy import stats
from scipy.cluster.hierarchy import cophenet, linkage
from scipy.spatial.distance import pdist
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import (
    adjusted_rand_score,
    calinski_harabasz_score,
    davies_bouldin_score,
    silhouette_score,
)
from sklearn.mixture import GaussianMixture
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


# ---- Module 04b: factor analysis -------------------------------------------------------------------


def kmo_bartlett(df_z: pd.DataFrame) -> dict:
    """KMO, MSA per variable, Bartlett. Pilot: KMO 0.855, MINOR_AXIS lowest 0.60, Bartlett chi2 18,610, df 78."""
    raise NotImplementedError


def fit_factor_model(df_z: pd.DataFrame, n_factors: int, rotation: str) -> dict:
    """Maximum likelihood factors; rotation 'varimax' or 'promax'. Pilot: 3 factors, cumulative variance 0.804."""
    raise NotImplementedError


# ---- Modules 05a/05b: LDA and QDA -----------------------------------------------------------------


def cv_classifier(df: pd.DataFrame, model: str, priors: str = "proportional") -> dict:
    """Repeated 5-fold stratified CV on raw predictors, transform fitted inside each fold. model 'lda' or 'qda'. Keys: cv_acc, cv_sd, confusion, per-class sensitivity.
    Expected: LDA and QDA about 0.92, majority-class baseline 0.227."""
    raise NotImplementedError


def holdout_errors(df: pd.DataFrame, model: str) -> dict:
    """70/30 stratified split: APER and AER. Pilot: LDA 0.059 / 0.089, QDA 0.032 / 0.085."""
    raise NotImplementedError


# ---- Module 06: clustering --------------------------------------------------------------------------


def cluster_labels(x: np.ndarray, method: str, k: int) -> np.ndarray:
    """Cluster labels for method 'kmeans', 'ward' or 'gmm' (Gaussian mixture) with k groups."""
    if method == "kmeans":
        return KMeans(k, n_init=20, random_state=config.SEED).fit_predict(x)
    if method == "ward":
        return AgglomerativeClustering(k, linkage="ward").fit_predict(x)
    return GaussianMixture(k, n_init=5, random_state=config.SEED).fit_predict(x)


def kmeans_selection(df_z: pd.DataFrame, ks: range, method: str = "kmeans") -> pd.DataFrame:
    """Quality of a clustering for each k. silhouette and calinski_harabasz: higher is better; davies_bouldin and
    inertia (within-cluster sum of squares): lower is better. ari_class compares with the cultivars and is only
    descriptive, never used to choose k. Pilot: k-means silhouette 0.441 at k = 2."""
    x = df_z[config.PREDICTORS].to_numpy()
    rows = []
    for k in ks:
        lab = cluster_labels(x, method, k)
        centres = np.array([x[lab == g].mean(axis=0) for g in range(k)])
        rows.append({"k": k, "silhouette": silhouette_score(x, lab), "calinski_harabasz": calinski_harabasz_score(x, lab),
                     "davies_bouldin": davies_bouldin_score(x, lab), "inertia": ((x - centres[lab]) ** 2).sum(),
                     "smallest_cluster": np.bincount(lab).min(),
                     "ari_class": adjusted_rand_score(df_z[config.GROUP], lab)})
    return pd.DataFrame(rows).set_index("k")


def silhouette_without_groups(df_z: pd.DataFrame, ks: range, n_sim: int = 20) -> pd.DataFrame:
    """Reality check: k-means silhouette on simulated data with the same means and correlations but only one group
    (multivariate normal). Rows = simulations, columns = k."""
    x = df_z[config.PREDICTORS].to_numpy()
    rng = np.random.default_rng(config.SEED)
    out = []
    for _ in range(n_sim):
        sim = rng.multivariate_normal(x.mean(axis=0), np.cov(x.T), len(x))
        out.append({k: silhouette_score(sim, cluster_labels(sim, "kmeans", k)) for k in ks})
    return pd.DataFrame(out)


def ward_clustering(df_z: pd.DataFrame) -> dict:
    """Hierarchical clustering of P13 with four linkage methods.
    Keys: linkage (method -> linkage matrix), cophenetic (method -> correlation between the real distances
    and the distances implied by the tree). Pilot: average 0.757, Ward 0.708, complete 0.629, single 0.447."""
    x = df_z[config.PREDICTORS].to_numpy()
    trees = {m: linkage(x, method=m) for m in ["single", "complete", "average", "ward"]}
    distances = pdist(x)
    return {"linkage": trees, "cophenetic": {m: cophenet(t, distances)[0] for m, t in trees.items()}}


def cluster_stability(df_z: pd.DataFrame, k: int, n_rep: int = 50) -> np.ndarray:
    """Bootstrap stability of k-means. Each repeat refits on fruit resampled with replacement, assigns all fruit to the
    new centres and compares with the original clusters (ARI, 1 = identical). Returns one ARI per repeat.
    Pilot: mean 0.984, minimum 0.900 at k = 2."""
    x = df_z[config.PREDICTORS].to_numpy()
    reference = cluster_labels(x, "kmeans", k)
    rng = np.random.default_rng(config.SEED)
    scores = []
    for _ in range(n_rep):
        sample = x[rng.integers(0, len(x), len(x))]
        model = KMeans(k, n_init=20, random_state=config.SEED).fit(sample)
        scores.append(adjusted_rand_score(reference, model.predict(x)))
    return np.array(scores)


def clustering_variable_check(df_z: pd.DataFrame, ks: range) -> tuple[pd.DataFrame, dict[str, pd.DataFrame]]:
    """Repeat k-means with other variable sets to see whether the best number of groups depends on them.
    Returns a summary (one row per set) and the labels (set -> one column per k). Compare silhouettes only within
    a row, because each set has its own distances."""
    p13 = df_z[config.PREDICTORS]
    sets = {"All 13 variables": p13}
    for ch in ("RR", "RG", "RB"):
        sets[f"Width + 4 colour variables, channel {ch}"] = p13[["MINOR_AXIS", *[f"{m}{ch}" for m in ("Mean", "StdDev", "Skew", "Kurtosis")]]]
    # width times sqrt(12): its variance equals that of the 12 standardized colour variables together
    sets["Width weighted like all colour together"] = p13.assign(MINOR_AXIS=p13["MINOR_AXIS"] * np.sqrt(len(config.PREDICTORS) - 1))
    sets["Width + mean of channel RR"] = p13[["MINOR_AXIS", "MeanRR"]]
    main = cluster_labels(p13.to_numpy(), "kmeans", 2)
    rows, labels = {}, {}
    for name, data in sets.items():
        x = data.to_numpy()
        lab = pd.DataFrame({k: cluster_labels(x, "kmeans", k) for k in ks}, index=df_z.index)
        sil = lab.apply(lambda column: silhouette_score(x, column))
        ari = lab.apply(lambda column: adjusted_rand_score(df_z[config.GROUP], column))
        rows[name] = {"best number of groups": sil.idxmax(), "silhouette, 2 groups": sil[2], "silhouette, 3 groups": sil[3],
                      "ARI with light/dark, 2 groups": adjusted_rand_score(main, lab[2]),
                      "best ARI with cultivar": ari.max(), "at number of groups": ari.idxmax()}
        labels[name] = lab
    return pd.DataFrame(rows).T.astype({"best number of groups": int, "at number of groups": int}), labels


# ---- Module 07: CCA (bonus) -------------------------------------------------------------------------


def run_cca(a: pd.DataFrame, b: pd.DataFrame) -> dict:
    """Canonical correlations, sequential Wilks, loadings, held-out check.
    Pilot: 0.955, 0.822, 0.640, 0.414, 0.318, 0.032; roots 1 to 5 significant, root 6 not."""
    raise NotImplementedError
