# Index Options Quantitative Research & Strategy Development

## Overview
This project focuses on designing, implementing, and optimizing high-performance algorithmic trading strategies in the **Index Options** market. It includes:
- **Options Market Data Collection & Analysis**
- **Volatility Surface Modeling & Option Pricing**
- **Backtesting of Index Options Trading Strategies**
- **Risk Management Techniques for Optimal Performance**
- **Machine Learning for Predictive Option Trading Models**

## Features
### 1. Options Data Collection & Analysis
- Fetches real-time and historical **options chain data** from an API.
- Computes **implied volatility, Greeks (Delta, Gamma, Vega, Theta, Rho)**.
- Visualizes volatility surfaces to detect mispricing.

### 2. Options Trading Strategy Backtester
- Implements **Delta-neutral strategies (e.g., straddle, strangle, butterfly spreads)**.
- Backtests strategies with historical market data.
- Analyzes **PnL, Sharpe Ratio, and Drawdown**.

### 3. Machine Learning for Options Trading
- Predicts implied volatility movements using **regression models**.
- Uses **reinforcement learning** for optimal hedging.
- Applies **clustering techniques** to identify arbitrage opportunities.

### 4. Risk Management & Optimization
- Implements **dynamic hedging** to mitigate directional risk.
- Monitors **risk exposure (VaR, expected shortfall, max drawdown)**.
- Adapts strategy parameters dynamically based on market conditions.

## Installation
Install the necessary dependencies:
```sh
pip install numpy pandas matplotlib seaborn scikit-learn statsmodels yfinance
```

## Running the Option Market Data Collector
```sh
python options_data_collector.py
```

## Running the Options Strategy Backtester
```sh
python options_strategy_backtest.py
```

