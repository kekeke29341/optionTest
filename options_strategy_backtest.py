import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Simple delta-neutral straddle strategy
def backtest_straddle(df, investment=10000):
    df['returns'] = df['close'].pct_change()
    df['strategy_returns'] = abs(df['returns'])  # Straddle benefits from volatility
    df['cumulative_pnl'] = investment * (1 + df['strategy_returns']).cumprod()
    return df

# Load market data
data = yf.download("SPY", start="2023-01-01", end="2024-01-01")
data = data[['Close']]
data = data.rename(columns={'Close': 'close'})

# Run backtest
data = backtest_straddle(data)

# Plot performance
plt.figure(figsize=(12,6))
plt.plot(data.index, data['cumulative_pnl'], label='Straddle PnL')
plt.xlabel('Date')
plt.ylabel('Portfolio Value')
plt.title('Backtest: Delta-Neutral Straddle Strategy')
plt.legend()
plt.show()

