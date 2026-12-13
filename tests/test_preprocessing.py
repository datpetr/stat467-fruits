import pandas as pd
import pytest

from datefruit import config, preprocessing as pp

pytestmark = pytest.mark.skipif(not config.RAW.exists(), reason="raw file missing")


def test_drop_abnormal_removes_one_fruit_and_logs_it():
    clean, log = pp.drop_abnormal(pp.load_raw())
    assert len(clean) == 897 and len(log) == 1
    assert log.loc[0, "raw_row"] == 615 and 615 not in clean.index


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """Build the processed files in a temporary folder, so tests never rewrite data/processed/."""
    folder = tmp_path_factory.mktemp("processed")
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(config, "PROCESSED", folder)
        for name in ["CLEAN_RAW", "CLEAN_Z", "CLEANING_LOG", "FLAGGED_OUTLIERS"]:
            patch.setattr(config, name, folder / getattr(config, name).name)
        pp.build_clean_datasets()
        yield


def test_built_files_have_expected_shape_and_raw_row(built):
    raw, z = pd.read_csv(config.CLEAN_RAW), pd.read_csv(config.CLEAN_Z)
    assert raw.shape == (897, 17) and z.shape == (897, 15)
    assert list(z.columns) == ["raw_row"] + config.PREDICTORS + [config.GROUP]
    clean, _ = pp.drop_abnormal(pp.load_raw())
    assert list(raw["raw_row"]) == list(clean.index) == list(z["raw_row"])


def test_z_columns_are_standardized_and_not_heavy_tailed(built):
    z = pd.read_csv(config.CLEAN_Z)[config.PREDICTORS]
    assert z.mean().abs().max() < 1e-6 and (z.std() - 1).abs().max() < 0.01
    assert not pp.tail_check(z)["flagged"].any()


def test_drop_flagged_removes_the_listed_fruit_in_any_row_order(built):
    z, flagged = pd.read_csv(config.CLEAN_Z), set(pd.read_csv(config.FLAGGED_OUTLIERS)["raw_row"])
    for frame in (z, z.sample(frac=1, random_state=config.SEED).reset_index(drop=True), z.sort_values("MINOR_AXIS")):
        out = pp.drop_flagged(frame)
        assert len(out) == 886
        assert set(frame["raw_row"]) - set(out["raw_row"]) == flagged
    subset = z[z[config.GROUP] != "BERHI"]
    assert set(subset["raw_row"]) - set(pp.drop_flagged(subset)["raw_row"]) == flagged


def test_flagged_outliers_are_raw_rows_of_the_data(built):
    f = pd.read_csv(config.FLAGGED_OUTLIERS)
    assert len(f) == 11 and f["raw_row"].is_unique and (f["d2"] > f["limit"]).all()
    assert 615 not in set(f["raw_row"])
