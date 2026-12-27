"""Step 1: download, clean and load the past prices.

Run this file once to download the prices:  .venv\\Scripts\\python -m whynot.data
"""
from pathlib import Path

import pandas as pd
import yfinance as yf

DATA_FOLDER = Path(__file__).parent.parent / "data"
TICKERS = {"spy": "SPY", "vix": "^VIX"}  # our file name: Yahoo's code
START = "2015-01-01"
END = "2026-12-25"  # Yahoo stops the day before this. Fixed, so everyone gets the same days.
PRICE_COLUMNS = ["Open", "High", "Low", "Close"]


def download_prices(ticker):
    """Get daily prices from Yahoo. SPY prices are adjusted for dividends and splits."""
    prices = yf.Ticker(ticker).history(start=START, end=END, auto_adjust=True)
    if prices.empty:
        raise ValueError(f"Yahoo returned no prices for {ticker}. Try again in a few minutes.")
    prices.index = prices.index.tz_localize(None).normalize()  # keep the date, drop the time
    prices.index.name = "Date"
    return prices[PRICE_COLUMNS]


def check_prices(prices, name):
    """Stop with a clear message if the prices look wrong."""
    if prices.index.has_duplicates or not prices.index.is_monotonic_increasing:
        raise ValueError(f"{name}: dates are repeated or out of order")
    if prices.isna().any().any():
        raise ValueError(f"{name}: some prices are missing")
    if (prices <= 0).any().any():
        raise ValueError(f"{name}: some prices are zero or negative")

    # The high must be the day's top price and the low its bottom price.
    # The tiny allowance covers rounding in the adjusted prices.
    allowance = 1e-6 * prices["Close"]
    too_low = prices["High"] + allowance < prices[["Open", "Close"]].max(axis=1)
    too_high = prices["Low"] - allowance > prices[["Open", "Close"]].min(axis=1)
    if (too_low | too_high).any():
        raise ValueError(f"{name}: a high or low price does not fit its day")


def save_data():
    """Download, check and save each set of prices."""
    DATA_FOLDER.mkdir(exist_ok=True)
    for name, ticker in TICKERS.items():
        prices = download_prices(ticker)
        check_prices(prices, name)
        prices.to_csv(DATA_FOLDER / f"{name}.csv")
        print(f"{name}: {len(prices)} days, {prices.index[0].date()} to {prices.index[-1].date()}")


def load_data():
    """Return one table: SPY's prices plus the VIX close, for days that have both."""
    spy = pd.read_csv(DATA_FOLDER / "spy.csv", index_col="Date", parse_dates=True)
    vix = pd.read_csv(DATA_FOLDER / "vix.csv", index_col="Date", parse_dates=True)
    return spy.join(vix["Close"].rename("VIX"), how="inner")


if __name__ == "__main__":
    save_data()
    print(f"Days with both SPY and VIX: {len(load_data())}")
