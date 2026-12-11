"""Statistical functions for modules 03 to 07. Stubs: each owner writes their own.

Reference values in the docstrings are from the first pilot run (Claude, 2026-12-06). They are only a
check for your own result; a mismatch means a mistake or a different choice, so find out which.
No plotting, printing or file writing here.
"""

import numpy as np
import pandas as pd
from scipy import stats
from scipy.cluster.hierarchy import cophenet, linkage
from scipy.spatial.distance import pdist
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score, silhouette_score
from sklearn.mixture import GaussianMixture

from datefruit import config

# ---- Module 03a: assumptions ---------------------------------------------------------------------


def mardia_test(x: np.ndarray) -> dict:
    """Mardia skewness and kurtosis. Keys: skew_stat, skew_p, kurt_b2, kurt_z.
    Pilot (13 predictors): skewness 17,179 raw and 4,578 transformed; kurtosis z 136.2 and 16.1."""
    raise NotImplementedError


def mahalanobis_outliers(x: np.ndarray, alpha: float = 0.001) -> pd.Series:
    """Squared Mahalanobis distance and flag above the chi-square cut-off. Pilot: 15 raw, 11 transformed."""
    raise NotImplementedError


def box_m(groups: list[np.ndarray]) -> dict:
    """Box's M (use log-determinants). Keys: m, chi2, df, p. Pilot: 7,065.6 raw, 4,739.0 transformed, df 546, p = 0."""
    raise NotImplementedError


def levene_by_variable(df: pd.DataFrame, cols: list[str], group: str) -> pd.DataFrame:
    """Median-centred Levene test per variable. Expected: 13 of 13 reject raw, 12 of 13 transformed."""
    raise NotImplementedError


# ---- Module 03b: mean vectors and MANOVA ----------------------------------------------------------


def hotelling_one_sample(x: np.ndarray, mu0: np.ndarray) -> dict:
    """T2, F, p. mu0 must be a fixed reference, never a mean estimated from data (that rejects far too often).
    Module 03b reports simultaneous_ci instead."""
    raise NotImplementedError


def hotelling_two_sample(x: np.ndarray, y: np.ndarray) -> dict:
    """Separate-covariance T2 with null-centred bootstrap p (permutation is invalid when covariances differ).
    DOKOL (204) vs SAFAVI (198): about 7,793 (pooled T2 about 7,755)."""
    raise NotImplementedError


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
    raise NotImplementedError


def bootstrap_wald(df_z: pd.DataFrame, n_boot: int = 2000) -> dict:
    """Separate-covariance Wald statistic for the 7 cultivars; p from a bootstrap with every group shifted to a
    common mean. Expected: about 31,096, bootstrap 95% cutoff about 124."""
    raise NotImplementedError


def anova_eta2(df_z: pd.DataFrame) -> pd.DataFrame:
    """Welch ANOVA per variable (Holm-adjusted p) and eta2. Expected eta2: MINOR_AXIS 0.888, MeanRR 0.772, KurtosisRG 0.757, StdDevRG 0.406."""
    raise NotImplementedError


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


# ---- Module 07: CCA (bonus) -------------------------------------------------------------------------


def run_cca(a: pd.DataFrame, b: pd.DataFrame) -> dict:
    """Canonical correlations, sequential Wilks, loadings, held-out check.
    Pilot: 0.955, 0.822, 0.640, 0.414, 0.318, 0.032; roots 1 to 5 significant, root 6 not."""
    raise NotImplementedError
