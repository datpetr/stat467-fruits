import numpy as np
import pandas as pd
from scipy import stats

from datefruit import analysis


def test_two_groups_wald_is_separate_covariance_t2():
    rng = np.random.default_rng(2)
    x, y = rng.normal(0, 1, (60, 3)), rng.normal(0.5, 2, (90, 3))
    d = x.mean(axis=0) - y.mean(axis=0)
    t2 = d @ np.linalg.solve(np.cov(x.T) / 60 + np.cov(y.T) / 90, d)
    assert np.isclose(analysis.wald_statistic([x, y]), t2)


def test_two_sample_with_one_variable_matches_t_tests():
    rng = np.random.default_rng(3)
    x, y = rng.normal(0, 1, (40, 1)), rng.normal(1, 3, (70, 1))
    r = analysis.hotelling_two_sample(x, y, n_boot=200)
    welch, pooled = stats.ttest_ind(x, y, equal_var=False), stats.ttest_ind(x, y)
    assert np.isclose(r["t2_separate"], welch.statistic[0] ** 2)
    assert np.isclose(r["t2_pooled"], pooled.statistic[0] ** 2)
    assert np.isclose(r["p_pooled"], pooled.pvalue[0])


def test_bootstrap_p_is_large_without_a_difference_and_minimal_with_a_big_one():
    rng = np.random.default_rng(4)
    a, b = rng.normal(0, 1, (100, 2)), rng.normal(0, 3, (80, 2))
    same = [a - a.mean(axis=0), b - b.mean(axis=0)]
    assert analysis.null_bootstrap(same, n_boot=200)["p_boot"] == 1
    assert analysis.null_bootstrap([a, b + 10], n_boot=200)["p_boot"] == 1 / 201


def test_one_variable_gives_ordinary_t_interval():
    x = pd.DataFrame({"a": np.random.default_rng(0).normal(10, 2, 50)})
    ci = analysis.simultaneous_ci(x).loc["a"]
    low, high = stats.t.interval(0.95, 49, loc=x.a.mean(), scale=stats.sem(x.a))
    assert np.allclose([ci.t2_low, ci.bonf_low, ci.t2_high, ci.bonf_high], [low, low, high, high])


def test_three_variables_t2_is_wider_than_bonferroni_and_bootstrap_agrees():
    x = pd.DataFrame(np.random.default_rng(1).normal(0, 1, (200, 3)), columns=list("abc"))
    ci = analysis.simultaneous_ci(x)
    assert (ci.t2_low < ci.bonf_low).all() and (ci.t2_high > ci.bonf_high).all()
    assert np.allclose(ci[["boot_low", "boot_high"]], ci[["bonf_low", "bonf_high"]], atol=0.05)
