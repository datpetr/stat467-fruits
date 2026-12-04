import numpy as np
import pandas as pd

from skillcraft import analysis, config, plotting
from skillcraft.preprocessing import league_group


def _data() -> tuple[pd.DataFrame, pd.DataFrame]:
    df_raw = pd.read_csv(config.CLEAN_RAW_NO_IMPUTATION)
    return df_raw, analysis.no_imputation_z(df_raw)


def test_variable_table_skew_counts():
    """Acceptance value: 11 behaviour variables with |skew| > 1 before, 0 after."""
    df_raw, df_z = _data()
    table = analysis.variable_table(df_raw, df_z)
    behaviour = table.loc[config.BEHAVIOUR_VARS]
    assert (behaviour["skew_before"].abs() > 1).sum() == 11
    assert (table["skew_after"].abs() > 1).sum() == 0
    assert table.loc["TotalHours", "n_missing"] == 64


def test_top_correlation_is_pacs_and_latency():
    """Acceptance value: NumberOfPACs and ActionLatency, r about -0.87."""
    _, df_z = _data()
    top = analysis.top_correlations(df_z, n_top=1).iloc[0]
    assert {top["var_1"], top["var_2"]} == {"NumberOfPACs", "ActionLatency"}
    assert np.isclose(top["r"], -0.87, atol=0.005)
    assert top["ci_low"] < top["r"] < top["ci_high"]


def test_league_differences_known_values():
    """Kruskal-Wallis on a toy example and epsilon squared on the real data."""
    toy = pd.DataFrame(
        {"LeagueIndex": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 8], "x": range(14)}
    )
    groups_7 = league_group(toy["LeagueIndex"])
    result = analysis.league_differences(toy, ["x"], groups_7).loc["x"]
    assert result["df"] == 6
    assert result["Bronze"] == 0.5
    assert result["GM-Pro"] == 12.5
    groups_8 = analysis.league_names(toy["LeagueIndex"])
    result_8 = analysis.league_differences(toy, ["x"], groups_8).loc["x"]
    assert result_8["df"] == 7
    assert result_8["GrandMaster"] == 12
    assert result_8["Pro"] == 13
    df_raw, _ = _data()
    real = analysis.league_differences(
        df_raw,
        ["ActionLatency", "UniqueUnitsMade"],
        league_group(df_raw["LeagueIndex"]),
    )
    assert np.isclose(real.loc["ActionLatency", "epsilon2"], 0.48, atol=0.01)
    assert real.loc["UniqueUnitsMade", "epsilon2"] < 0.03


def test_no_imputation_z_keeps_missing_and_standardizes():
    df_raw, df_z = _data()
    assert df_z.shape == (3394, 18)
    assert df_z["TotalHours"].isna().sum() == 64
    assert np.allclose(df_z.mean(), 0, atol=1e-9)
    assert np.allclose(df_z.std(), 1, atol=1e-3)


def test_violins_add_gm_pro_as_ninth_group():
    df_raw, _ = _data()
    groups_8 = analysis.league_names(df_raw["LeagueIndex"])
    fig = plotting.plot_violins_by_league(df_raw, ["APM"], groups_8, show_gm_pro=True)
    labels = [t.get_text() for t in fig.axes[0].get_xticklabels()]
    assert labels == config.LEAGUE_LABELS + ["GM-Pro"]
