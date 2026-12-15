import pandas as pd

from options.proxy import straddle_proxy


def test_absolute_move_compounds_from_the_investment():
    close = pd.Series([100.0, 110.0, 99.0])
    curve = straddle_proxy(close, investment=1_000)
    assert pd.isna(curve.iloc[0])
    assert round(curve.iloc[1], 6) == 1_100
    assert round(curve.iloc[2], 6) == 1_210
