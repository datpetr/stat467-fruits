from skillcraft import config
from skillcraft.preprocessing import load_raw


def test_behaviour_vars_count():
    assert len(config.BEHAVIOUR_VARS) == 15


def test_raw_shape():
    df = load_raw()
    assert df.shape == (3395, 20)
    assert set(config.BEHAVIOUR_VARS + config.BACKGROUND_VARS) <= set(df.columns)
