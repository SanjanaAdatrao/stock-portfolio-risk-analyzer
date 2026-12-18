#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 17:15:41 2026

@author: sanjanaadatrao
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf

start_date = "2023-01-01"
trading_days = 252

def get_tickers():
    # Keeps asking for tickers until the user presses Enter on a blank line. Duplicates are ignored.
    tickers = []
    print("Enter the stock tickers one at a time. Press Enter on a blank line to finish.")
    while True:
        entry = input("Ticker: ").strip().upper()
        if entry == "":
            break
        if entry in tickers:
            print(f"{entry} is already in the portfolio.")
        else:
            tickers.append(entry)
    if len(tickers) == 0:
        print("No tickers were entered.")
        return None
    return tickers

# Function downloads the prices for the tickers from Yahoo
def load_prices(tickers):
    # Downloads the daily prices from Yahoo Finance
    # "Close" holds the closing price which is one column per ticker
    try:
        data = yf.download(tickers, start = start_date)
        prices = data["Close"]
    except Exception as e:
        print("Error downloading from Yahoo Finance:", e)
        return None
    
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(tickers[0])
        
    if prices.dropna(how = "all").empty:
        print("Yahoo Finance returned no price data")
        return None
    
    # Only keeps the tickers that have real data
    valid_tickers = []
    for ticker in tickers:
        if ticker not in prices.columns:
            print(f"{ticker} is invalid or not in the data.")
        elif prices[ticker].dropna().empty:
            print(f"{ticker} has no price data.")
        else:
            valid_tickers.append(ticker)
        
    if len(valid_tickers) == 0:
        print("None of the tickers have usable price data.")
        return None
    
    # Only keeps valid tickers, puts the dates in order, and drops any dates where a stock
    # is missing a price
    prices = prices[valid_tickers]
    prices = prices.sort_index()
    prices = prices.dropna()
    
    if len(prices) < 3:
        print("There were not enough dates with complete price data (3 are needed).")
        return None
    
    print(f"\nAnalyzing {len(prices)} trading days, {prices.index[0].date()} to {prices.index[-1].date()}")
    
    return prices


def analyze_stocks(prices):
    cumulative_returns = pd.DataFrame(index = prices.index)
    ticker_list = []
    total_return_list = []
    volatility_list = []
    
    for ticker in prices.columns:
        price_list = list(prices[ticker])
        first_price = price_list[0]
        last_price = price_list[-1]
        
        # Shows how much each stock's price changed since the first day
        cumulative_returns[ticker] = (prices[ticker] - first_price) / first_price
        total_return = (last_price - first_price) / first_price * 100
        
        daily_return_list = []
        for i in range(1, len(price_list)):
            yesterday_price = price_list[i-1]
            today_price = price_list[i]
            daily_return = (today_price - yesterday_price) / yesterday_price
            daily_return_list.append(daily_return)
        
        # Volatility shows how much the daily returns fluctuate,
        # scaled to one year and shown as a percent
        volatility = np.std(daily_return_list, ddof=1) * np.sqrt(trading_days) * 100
        
        ticker_list.append(ticker)
        total_return_list.append(total_return)
        volatility_list.append(volatility)
    
    summary = pd.DataFrame({"Ticker": ticker_list, "Total Return (%)": total_return_list, "Annual Volatility (%)": volatility_list})
    
    summary = summary.sort_values(by="Total Return (%)", ascending = False)
    print("\nSummary:")
    print(summary.round(2).to_string(index=False))
    
    return cumulative_returns, summary

def plot_stocks(cumulative_returns, summary):
    # This graph shows how much each stock's price has grown or dropped since the first day
    # Each line signifies one stock
    plt.figure(figsize = (10,6))
    for ticker in cumulative_returns.columns:
        plt.plot(cumulative_returns.index, cumulative_returns[ticker] * 100, label = ticker)
    plt.title("Cumulative Returns by Holding")
    plt.xlabel("Date")
    plt.ylabel("Cumulative return (%)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
       
    # This graph shows the total change in each stock's price from the first day to the last day
    # Each bar signifies one stock, green = stock gained value, red = stock lost value
    colors = []
    for value in summary["Total Return (%)"]:
        if value >= 0:
            colors.append("green")
        else:
            colors.append("red")
                
    plt.figure(figsize=(8,6))
    plt.bar(summary["Ticker"], summary["Total Return (%)"], color = colors)
    plt.title("Total Return by Holding")
    plt.xlabel("Ticker")
    plt.ylabel("Total return (%)")
    plt.grid(axis = "y", alpha = 0.3)
    plt.show()
  
# Main program      
tickers = get_tickers()
        
if tickers is not None:
    prices = load_prices(tickers)

    if prices is not None:
        cumulative_returns, summary = analyze_stocks(prices)
        plot_stocks(cumulative_returns, summary)

