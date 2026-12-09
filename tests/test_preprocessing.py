import pandas as pd
import pytest

from datefruit import config, preprocessing as pp

pytestmark = pytest.mark.skipif(not config.RAW.exists(), reason="raw file missing")


def test_drop_abnormal_removes_one_fruit_and_logs_it():
    clean, log = pp.drop_abnormal(pp.load_raw())
    assert len(clean) == 897 and len(log) == 1
    assert log.loc[0, "raw_row"] == 615 and 615 not in clean.index


def test_built_files_have_expected_shape_and_no_id_column():
    pp.build_clean_datasets()
    raw, z = pd.read_csv(config.CLEAN_RAW), pd.read_csv(config.CLEAN_Z)
    assert raw.shape == (897, 16) and z.shape == (897, 14)
    assert list(z.columns) == config.PREDICTORS + [config.GROUP]
    assert not {"raw_row", "row_id"} & (set(raw.columns) | set(z.columns))


def test_z_columns_are_standardized_and_not_heavy_tailed():
    z = pd.read_csv(config.CLEAN_Z)[config.PREDICTORS]
    assert z.mean().abs().max() < 1e-6 and (z.std() - 1).abs().max() < 0.01
    assert not pp.tail_check(z)["flagged"].any()


def test_drop_flagged_removes_the_listed_fruit():
    pp.build_clean_datasets()
    z, flagged = pd.read_csv(config.CLEAN_Z), pd.read_csv(config.FLAGGED_OUTLIERS)
    out = pp.drop_flagged(z)
    assert len(out) == 886
    raw = pp.load_raw()  # the mapping must hit the same fruit: compare class and one value with the raw file
    clean, _ = pp.drop_abnormal(raw)
    pos = [clean.index.get_loc(r) for r in flagged["raw_row"]]
    assert list(z.loc[pos, config.GROUP]) == list(flagged[config.GROUP])
    assert set(z.index) - set(out.index) == set(pos)


def test_flagged_outliers_are_raw_rows_of_the_data():
    f = pd.read_csv(config.FLAGGED_OUTLIERS)
    assert len(f) == 11 and f["raw_row"].is_unique and (f["d2"] > f["limit"]).all()
    assert 615 not in set(f["raw_row"])
