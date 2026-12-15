"""A long-straddle proxy on the underlying's daily closes.

A priced straddle needs the option chain, strikes, and implied volatility.
This function does not have those. It treats the absolute underlying return
as the payoff, which is the direction a long straddle wants and nothing else.
"""

from __future__ import annotations

import pandas as pd


def straddle_proxy(close: pd.Series, investment: float = 10_000.0) -> pd.Series:
    returns = close.pct_change()
    growth = (1 + returns.abs()).cumprod()
    return investment * growth
