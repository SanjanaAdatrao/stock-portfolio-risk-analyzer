# Stock Portfolio & Risk Analyzer

## Overview
A Python-based financial analysis tool that retrieves historical stock price data from Yahoo Finance to evaluate investment returns, annualized volatility, and portfolio risk.

Users can enter stock tickers to compare investment performance and understand the relationship between potential returns and risk.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Yahoo Finance (yfinance)

## Key Features
- Retrieves historical stock price data for user-selected tickers.
- Calculates daily and cumulative investment returns.
- Measures annualized volatility to evaluate investment risk.
- Creates visualizations comparing total returns and cumulative performance.
- Handles invalid stock ticker inputs.

## Results & Analysis

Analyzed 985 trading days across four companies: NVIDIA (NVDA), Tesla (TSLA), Intel (INTC), and Coca-Cola (KO).

| Stock | Total Return | Annualized Volatility |
|---|---:|---:|
| NVDA | 874.48% | 51.28% |
| TSLA | 279.88% | 57.46% |
| INTC | 127.00% | 63.13% |
| KO | 70.59% | 15.99% |

NVIDIA achieved the highest total return, while Coca-Cola experienced the lowest annualized volatility. This demonstrates the importance of evaluating both investment performance and risk when comparing stocks.

## Project Visualizations

### Total Returns
[View Total Returns Chart](total-returns-chart.pdf)

### Cumulative Returns
[View Cumulative Returns Chart](cumulative-returns-chart.pdf)

### Portfolio Analysis Results
[View Portfolio Analysis Results](portfolio-analysis-results.pdf)

## What I Learned
- Applying Python to financial data analysis.
- Using Pandas and NumPy to manipulate and analyze historical stock data.
- Calculating investment returns and annualized volatility.
- Communicating financial insights through data visualizations.

## How to Run the Program

### 1. Requirements
- Python installed on your computer.
- An active internet connection to retrieve historical stock price data from Yahoo Finance.

The program uses the following Python libraries:
- yfinance – retrieves historical stock price data
- pandas – organizes and analyzes stock data
- numpy – performs numerical calculations
- matplotlib – creates data visualizations

### 2. Install Dependencies

Install the required libraries by running:

```bash
pip install yfinance pandas numpy matplotlib
```

### 3. Run the Program

Download or clone this repository, navigate to the project folder, and run:

```bash
python "Stock Portfolio Analyzer.py"
```

### 4. Analyze Stocks

Enter stock ticker symbols to compare historical investment returns, cumulative performance, and annualized volatility. The program generates visualizations to help users evaluate the relationship between investment returns and risk.
