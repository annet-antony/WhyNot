from pathlib import Path
import pandas as pd
import yfinance as yf

DATA_FOLDER = Path(__file__).parent.parent / "data"
TICKERS = {"spy": "SPY", "vix": "^VIX", "hyg": "HYG", "ief": "IEF", "rsp": "RSP"} # filename
START = "2015-01-01"
END = "2026-12-25"  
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
    """Return one table: SPY's prices plus the VIX, HYG, IEF and RSP closes."""
    table = pd.read_csv(DATA_FOLDER / "spy.csv", index_col="Date", parse_dates=True)
    for name in ["vix", "hyg", "ief", "rsp"]:
        other = pd.read_csv(DATA_FOLDER / f"{name}.csv", index_col="Date", parse_dates=True)
        table = table.join(other["Close"].rename(name.upper()), how="inner")
    return table


if __name__ == "__main__":
    save_data()
    print(f"Days with all five: {len(load_data())}")


