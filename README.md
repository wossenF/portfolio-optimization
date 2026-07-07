# Time Series Forecasting for Portfolio Management Optimization

## Overview

This project focuses on applying time series forecasting and portfolio optimization techniques to support data-driven investment decisions for **Guide Me in Finance (GMF) Investments**.

The objective is to combine financial forecasting models with Modern Portfolio Theory (MPT) to develop an optimized investment strategy that balances risk and return.

The project analyzes three financial assets:

- **TSLA (Tesla)** - High-growth, high-risk equity asset
- **SPY (S&P 500 ETF)** - Diversified market exposure with moderate risk
- **BND (Vanguard Total Bond Market ETF)** - Low-risk fixed-income asset

Historical market data is collected using the **YFinance API**, forecasting models are developed using **ARIMA and LSTM**, and portfolio optimization is performed using **Modern Portfolio Theory**.

---

# Business Objective

Financial markets are complex and influenced by many unpredictable factors. GMF Investments aims to improve portfolio management by using data-driven insights to:

- Predict future market trends.
- Understand asset behavior and risk.
- Optimize portfolio allocation.
- Improve risk-adjusted returns.
- Support investment decisions with quantitative analysis.

The project recognizes that stock prices cannot be predicted perfectly due to market uncertainty. Therefore, forecasting models are used as decision-support tools rather than standalone prediction systems.

---

# Project Objectives

The main objectives of this project are:

1. Collect and preprocess historical financial data.
2. Perform exploratory data analysis to identify trends and volatility.
3. Build and compare time series forecasting models.
4. Forecast Tesla's future stock price movement.
5. Optimize portfolio allocation using Modern Portfolio Theory.
6. Evaluate investment performance through backtesting.
7. Provide actionable investment insights.

---

# Dataset

## Data Source

Financial data is obtained using:

- **YFinance Python Library**

## Assets

| Asset | Ticker | Description | Risk Profile |
|---|---|---|---|
| Tesla | TSLA | Electric vehicle and technology company | High Risk |
| Vanguard Total Bond Market ETF | BND | U.S. investment-grade bond ETF | Low Risk |
| S&P 500 ETF | SPY | Tracks the S&P 500 index | Moderate Risk |


## Data Features

The dataset contains:

- Date
- Open price
- High price
- Low price
- Closing price
- Adjusted closing price
- Trading volume

---


---

# Technologies Used

## Programming Language

- Python

## Data Analysis

- Pandas
- NumPy

## Data Visualization

- Matplotlib
- Plotly
- Seaborn

## Financial Data

- YFinance

## Statistical Modeling

- Statsmodels
- pmdarima

## Deep Learning

- TensorFlow
- Keras

## Portfolio Optimization

- PyPortfolioOpt

## Development Tools

- Jupyter Notebook
- GitHub Actions
- Pytest

---

# Project Workflow

## Task 1: Data Preprocessing and Exploration

Activities:

- Extract historical financial data.
- Clean and prepare datasets.
- Analyze price trends.
- Calculate daily returns.
- Analyze volatility.
- Detect outliers.
- Perform stationarity testing.
- Calculate risk metrics.

Key outputs:

- Price trend visualization.
- Daily return analysis.
- Rolling volatility analysis.
- ADF stationarity test results.
- Value at Risk (VaR).
- Sharpe Ratio.

---

## Task 2: Time Series Forecasting Models

Two forecasting approaches are developed:

### ARIMA/SARIMA Model

A statistical forecasting model used to capture linear time series patterns.

Steps:

- Stationarity analysis.
- Parameter selection.
- Model training.
- Forecast generation.

Advantages:

- Interpretable.
- Efficient.
- Suitable for statistical forecasting.

---

### LSTM Neural Network

A deep learning model designed to capture complex sequential patterns.

Steps:

- Data normalization.
- Sequence generation.
- LSTM architecture design.
- Model training.
- Performance evaluation.

Advantages:

- Captures nonlinear relationships.
- Learns long-term dependencies.

---

## Task 3: Future Market Forecasting

The best-performing forecasting model is used to:

- Predict Tesla's future stock price.
- Generate 6-12 month forecasts.
- Analyze expected trends.
- Evaluate uncertainty using confidence intervals.

Outputs:

- Forecast visualization.
- Trend analysis.
- Market opportunities.
- Investment risks.

---

## Task 4: Portfolio Optimization

Modern Portfolio Theory is applied to create an optimized portfolio.

The process includes:

- Calculating expected returns.
- Computing covariance matrix.
- Generating the Efficient Frontier.
- Finding optimal portfolios.

Key portfolios:

### Maximum Sharpe Ratio Portfolio

Portfolio with the highest risk-adjusted return.

### Minimum Volatility Portfolio

Portfolio with the lowest investment risk.

Outputs:

- Efficient Frontier visualization.
- Portfolio allocation weights.
- Expected return.
- Portfolio volatility.
- Sharpe Ratio.

---

## Task 5: Portfolio Backtesting

The optimized portfolio is evaluated against a benchmark.


Evaluation metrics:

- Total Return
- Annualized Return
- Sharpe Ratio
- Maximum Drawdown

Outputs:

- Cumulative return comparison.
- Performance metrics table.
- Strategy evaluation.

---

# Key Financial Concepts Applied

## Efficient Market Hypothesis (EMH)

The project acknowledges that financial markets are difficult to predict because new information is quickly reflected in prices.

Forecasting models are therefore used to identify possible scenarios rather than provide guaranteed predictions.

---

## Modern Portfolio Theory (MPT)

MPT is used to construct portfolios that maximize expected return for a given level of risk.

The Efficient Frontier represents the set of optimal portfolios.

---

## Risk Management

Risk evaluation includes:

- Volatility analysis.
- Value at Risk.
- Sharpe Ratio.
- Maximum Drawdown.

---

# Installation and Setup

## Clone Repository

```bash
git clone https://github.com/wossenF/portfolio-optimization

cd portfolio-optimization


