import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Fetch options data
def get_option_chain(ticker):
    stock = yf.Ticker(ticker)
    expirations = stock.options
    options_data = []
    for exp in expirations:
        calls = stock.option_chain(exp).calls
        puts = stock.option_chain(exp).puts
        calls['type'] = 'call'
        puts['type'] = 'put'
        options_data.append(pd.concat([calls, puts]))
    return pd.concat(options_data)

# Analyze implied volatility distribution
def plot_implied_volatility(df):
    plt.figure(figsize=(12,6))
    plt.scatter(df['strike'], df['impliedVolatility'], c=(df['type'] == 'call'), cmap='coolwarm', label='Implied Volatility')
    plt.xlabel('Strike Price')
    plt.ylabel('Implied Volatility')
    plt.title('Implied Volatility Surface')
    plt.legend()
    plt.show()

options_data = get_option_chain("SPY")
plot_implied_volatility(options_data)

