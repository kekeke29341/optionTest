"""Download one ticker's listed calls and puts."""

from __future__ import annotations

import pandas as pd
import yfinance as yf


def option_chain(ticker: str) -> pd.DataFrame:
    listed = yf.Ticker(ticker)
    frames = []
    for expiry in listed.options:
        chain = listed.option_chain(expiry)
        calls = chain.calls.assign(type="call", expiry=expiry)
        puts = chain.puts.assign(type="put", expiry=expiry)
        frames.append(pd.concat([calls, puts], ignore_index=True))
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)
