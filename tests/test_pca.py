import numpy as np
import pandas as pd
from sklearn.preprocessing import PowerTransformer

from datefruit import analysis, config


def test_kmo_and_quadratic_screen():
    # Equicorrelation r=0.5 gives three partial correlations of 1/3.
    factor = np.linalg.cholesky(0.5 * (np.eye(3) + np.ones((3, 3))))
    centered = pd.DataFrame(np.vstack([factor.T, -factor.T]))
    np.testing.assert_allclose(analysis.pca_kmo(centered), 9 / 13)

    x = np.arange(-5, 6, dtype=float)
    data = pd.DataFrame({"a": x, "b": x**2, "c": 3 * x + 1})
    fits = analysis.pca_curvature(data).set_index(["x", "y"])
    assert len(fits) == 3
    np.testing.assert_allclose(fits.loc[("a", "b")], [0, 1, 0], atol=1e-12)
    np.testing.assert_allclose(fits.loc[("a", "c")], [1, 1, 1], atol=1e-12)
    np.testing.assert_allclose(fits.loc[("b", "c")], [0, 0, 1], atol=1e-12)


def test_shuffled_parallel_uses_independent_columns():
    # A joint row shuffle would leave this perfectly correlated pair unchanged.
    x = pd.DataFrame({"a": np.arange(60), "b": np.arange(60)})
    cutoffs = analysis.shuffled_parallel_analysis(x, n_sim=40)
    assert 1 < cutoffs[0] < 1.6 and 0 < cutoffs[1] < 1
    np.testing.assert_array_equal(cutoffs, analysis.shuffled_parallel_analysis(x, n_sim=40))


def test_bootstrap_recomputes_same_rank_axes_and_ignores_signs():
    rng = np.random.default_rng(config.SEED)
    df = pd.DataFrame(rng.normal(size=(60, 13)), columns=config.PREDICTORS)
    df[config.GROUP] = ["A", "B"] * 30
    df.index = 100 + 2 * df.index
    weights = analysis.pca_coordinates(df)[1].iloc[:, :4]
    draws = analysis.bootstrap_pca_axes(df, weights, n_boot=8)
    flipped = analysis.bootstrap_pca_axes(df, -weights, n_boot=8)
    pd.testing.assert_frame_equal(draws, flipped)
    assert draws.shape == (8, 4)
    rng = np.random.default_rng(config.SEED)
    rows = np.r_[rng.choice(np.arange(0, 60, 2), 30), rng.choice(np.arange(1, 60, 2), 30)]
    resampled = analysis.pca_coordinates(df.iloc[rows])[1].iloc[:, :4]
    np.testing.assert_allclose(draws.iloc[0], (weights * resampled).sum().abs(), atol=1e-10)


def test_pca_variance_and_width_reconstruction():
    """The plotted losses must match the actual errors after dropping components."""
    rng = np.random.default_rng(config.SEED)
    df = pd.DataFrame(rng.normal(size=(80, 13)), columns=config.PREDICTORS)
    df["MINOR_AXIS"] = 100 * (df["MeanRR"] + df["MINOR_AXIS"])
    df["raw_row"] = np.arange(len(df))
    df[config.GROUP] = "unused"
    x = df[config.PREDICTORS]
    z = (x - x.mean()) / x.std()
    summary = analysis.pca_summary(df)
    scores, weights, loadings = analysis.pca_coordinates(df)
    np.testing.assert_allclose(scores.var(), summary["eigenvalue"])
    np.testing.assert_allclose(scores @ weights.T, z, atol=1e-12)
    for k in (2, 3):
        residuals = z - scores.iloc[:, :k] @ weights.iloc[:, :k].T
        loss = 100 * residuals.var().mean()
        np.testing.assert_allclose(loss, summary.loc[k, "lost_pct"])
        width_share = loadings.loc["MINOR_AXIS"].iloc[:k].pow(2).sum()
        np.testing.assert_allclose(width_share, 1 - residuals["MINOR_AXIS"].var())


def test_reconstructed_width_in_pixels():
    """Inverse transformation should recover pixel units at each component count."""
    rng = np.random.default_rng(config.SEED)
    x = pd.DataFrame(rng.uniform(250, 650, (80, 13)), columns=config.PREDICTORS)
    transform = PowerTransformer()
    z = x.copy()
    z["MINOR_AXIS"] = transform.fit_transform(x[["MINOR_AXIS"]]).ravel()
    scores, weights, _ = analysis.pca_coordinates(z)
    recovered = analysis.reconstruct_width(x["MINOR_AXIS"], scores, weights)
    np.testing.assert_allclose(recovered.iloc[:, -1], x["MINOR_AXIS"], atol=1e-8)
    for k in (2, 3):
        scaled = transform.transform(recovered[[k]].rename(columns={k: "MINOR_AXIS"}))
        expected = scores.iloc[:, :k] @ weights.loc["MINOR_AXIS"].iloc[:k]
        np.testing.assert_allclose(scaled.ravel(), expected * z["MINOR_AXIS"].std(), atol=1e-9)


def test_pcr_nested_folds_and_baselines():
    """Selections and preprocessing must use only the corresponding training rows."""
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import StratifiedKFold

    rng = np.random.default_rng(config.SEED)
    frame = pd.DataFrame(rng.normal(size=(80, 13)), columns=config.PREDICTORS)
    frame[config.GROUP] = np.repeat(["first", "second"], 40)
    frame["raw_row"] = np.arange(len(frame)) + 100
    frame.index = frame["raw_row"] * 3
    y = 30 + frame["MINOR_AXIS"] + 2 * frame["MeanRR"] + rng.normal(size=len(frame))
    frame[config.PCR_TARGET] = y
    out = analysis.pcr_predictions(frame, y)
    assert out.index.equals(frame.index) and out.notna().all().all()
    np.testing.assert_allclose(out["PCR 13"], out["Transformed OLS"], atol=1e-9)
    outer = StratifiedKFold(n_splits=5, random_state=config.SEED, shuffle=True)
    for fold, (train, test) in enumerate(outer.split(frame, frame[config.GROUP]), 1):
        rows = out.iloc[test]
        assert rows["fold"].eq(fold).all() and rows["selected_k"].nunique() == 1
        k = rows["selected_k"].iloc[0]
        np.testing.assert_allclose(rows["Selected PCR"], rows[f"PCR {k}"])
        np.testing.assert_allclose(rows["Training mean"], y.iloc[train].mean())
        transform = PowerTransformer()
        z_train = transform.fit_transform(frame.iloc[train][config.PREDICTORS])
        z_test = transform.transform(frame.iloc[test][config.PREDICTORS])
        expected = LinearRegression().fit(z_train, y.iloc[train]).predict(z_test)
        np.testing.assert_allclose(rows["Transformed OLS"], expected)

    # Altering the outer test labels must not change training or inner selection.
    altered = y.copy()
    held_out = out["fold"] == 1
    altered[held_out] += 10000
    frame[config.PCR_TARGET] = altered
    frame["raw_row"] = -frame["raw_row"]
    changed = analysis.pcr_predictions(frame, altered)
    pd.testing.assert_frame_equal(
        out.loc[held_out].drop(columns="observed"),
        changed.loc[held_out].drop(columns="observed"),
    )


def test_pcr_scores_pool_squared_errors_before_taking_the_root():
    predictions = pd.DataFrame({
        "observed": [1.0, 3.0, 4.0],
        "PCR 1": [1.0, 3.0, 1.0],
        "fold": [1, 1, 2],
        "selected_k": [1, 1, 1],
    })
    row = analysis.pcr_scores(predictions).loc["PCR 1"]
    np.testing.assert_allclose(row["RMSE"], np.sqrt(3))
    np.testing.assert_allclose(row["Mean fold RMSE"], 1.5)
    np.testing.assert_allclose(row["MAE"], 1.0)


def test_held_out_errors_by_cultivar():
    """Check unequal group sizes, the sign of the error and row alignment."""
    import pytest

    rows = [80, 4, 37]
    cultivars = pd.Series(["A", "B", "A"], index=rows)
    predictions = pd.DataFrame({
        "observed": [8, 7, 6],
        "Width only": [5, 8, 10],
        "Raw OLS": [8, 7, 6],
        "PCR 4": [5, 7, 4],
        "Selected PCR": [7, 9, 6],
    }, index=rows)
    result = analysis.pcr_by_cultivar(predictions, cultivars)
    assert result.loc["A", "n"] == 2
    np.testing.assert_allclose(result.loc["A", "Width only RMSE"], np.sqrt(12.5))
    assert result.loc["B", "Selected PCR mean error"] == -2
    assert result.loc["A", "Selected PCR mean error"] == 0.5
    with pytest.raises(ValueError, match="cultivar"):
        analysis.pcr_by_cultivar(predictions, cultivars.sort_index())


def test_cultivar_baseline_uses_training_fruit_only():
    """The cultivar-only prediction is the mean length of that cultivar in the other folds."""
    import pandas as pd

    df = pd.DataFrame({name: np.arange(8.0) ** (i % 3 + 1) for i, name in enumerate(config.PREDICTORS)})
    df[config.PCR_TARGET] = [10.0, 20, 30, 40, 100, 200, 300, 400]
    df[config.GROUP] = ["A"] * 4 + ["B"] * 4
    predictions = pd.DataFrame({"observed": df[config.PCR_TARGET], "fold": [1, 2] * 4, "selected_k": 1,
                                "Width only": 0.0, "Raw OLS": 0.0})
    scores = analysis.pcr_cultivar_baselines(predictions, df)
    np.testing.assert_allclose(scores.loc["Cultivar only", "MAE"], 10 * 4 / 8 + 100 * 4 / 8)


def test_colour_groups_cover_the_colour_predictors():
    """The four groups split the 12 colour predictors, leaving only width out."""
    columns = [name for names in analysis.COLOUR_GROUPS.values() for name in names]
    assert sorted(columns) == sorted(name for name in config.PREDICTORS if name != "MINOR_AXIS")
