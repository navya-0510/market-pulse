#  Market Pulse - Stock Market Analysis

## Overview
An end-to-end data analytics project analyzing 5 stocks (AAPL, TSLA, GOOGL, RELIANCE.NS, TCS.NS) from 2023-2025 using both Python and R.

## Tools Used
- **Python** - Data collection, cleaning, EDA, interactive dashboard
- **R** - Statistical analysis, correlation, regression, volatility

## Libraries
- Python: yfinance, pandas, matplotlib, seaborn, plotly
- R: ggplot2, dplyr, corrplot, tidyr

## Project Steps
1. Data Collection - Fetched real stock data using yfinance
2. Data Cleaning - Handled missing values, calculated daily returns
3. EDA - Price trends, moving averages, return distributions
4. Interactive Dashboard - Built with Plotly
5. R Analysis - Correlation heatmap, volatility comparison, regression

## Key Findings
- TSLA is the most volatile stock
- US stocks (AAPL, GOOGL) show higher correlation with each other
- Indian stocks (RELIANCE, TCS) move more independently

## How to Run
```bash
pip install yfinance pandas matplotlib seaborn plotly
```
Then open `market-pulse.ipynb` in Jupyter and run all cells.
