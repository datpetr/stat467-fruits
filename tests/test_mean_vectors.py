import numpy as np
import pandas as pd
from scipy import stats

from datefruit import analysis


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
