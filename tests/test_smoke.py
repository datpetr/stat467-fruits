import pandas as pd
import pytest

from datefruit import config


def test_variable_sets_are_consistent():
    assert len(config.PREDICTORS) == 13
    assert len(config.DROPPED) == 19
    used = set(config.PREDICTORS) | {config.GROUP, config.PCR_TARGET, config.DISCRETE} | set(config.DROPPED)
    assert len(used) == 35


@pytest.mark.skipif(not config.RAW.exists(), reason="raw file missing")
def test_raw_file_shape_and_columns():
    df = pd.read_csv(config.RAW)
    assert df.shape == (898, 35)
    assert df.isna().sum().sum() == 0
    assert set(config.PREDICTORS) | set(config.DROPPED) | {config.GROUP, config.PCR_TARGET, config.DISCRETE} == set(df.columns)
