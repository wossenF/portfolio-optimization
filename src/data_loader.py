import yfinance as yf

def load_data(ticker, start, end):
    return yf.download(ticker, start="2015-01-01", end="2026-06-30")

import yfinance as yf

