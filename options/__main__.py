"""Print the proxy equity curve for one ticker's daily closes."""

from __future__ import annotations

import argparse

import yfinance as yf

from options.proxy import straddle_proxy


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticker", default="SPY")
    parser.add_argument("--start", default="2023-01-01")
    parser.add_argument("--end", default="2024-01-01")
    parser.add_argument("--investment", type=float, default=10_000.0)
    args = parser.parse_args()

    history = yf.download(args.ticker, start=args.start, end=args.end, progress=False)
    close = history["Close"]
    if hasattr(close, "columns"):
        close = close.iloc[:, 0]
    curve = straddle_proxy(close, args.investment)
    print(f"{args.ticker}  start {args.investment:.0f}  end {curve.iloc[-1]:.2f}")


if __name__ == "__main__":
    main()
