"""Step 4: position size, stop-loss and overall loss limit."""
import pandas as pd

from whynot.data import load_data

RISK_PER_TRADE = 0.01   # plan to lose at most 1% of the account on one trade
STOP_RANGES = 2         # put the stop-loss 2 average daily ranges below the buying price
RANGE_DAYS = 14         # days used for the average daily range (ATR)
MAX_ACCOUNT_LOSS = 0.15  # stop trading for good after a 15% fall from the peak
MONTHLY_TARGET = 0.01   # aim for 1% profit a month


def average_range(prices):
    """How many dollars SPY usually moves in a day (ATR), using only prices up to that day."""
    yesterday = prices["Close"].shift(1)
    top = prices["High"].combine(yesterday, max)     # include any jump up overnight
    bottom = prices["Low"].combine(yesterday, min)   # include any drop overnight
    return (top - bottom).rolling(RANGE_DAYS).mean()


def stop_price(buy_price, daily_range):
    """The price where we give up and sell to stop the loss."""
    return buy_price - STOP_RANGES * daily_range


def position_size(account, buy_price, stop):
    """How many whole shares to buy, so that hitting the stop loses about 1% of the account."""
    money_at_risk = account * RISK_PER_TRADE
    loss_per_share = buy_price - stop
    shares_by_risk = money_at_risk / loss_per_share
    shares_we_can_afford = account / buy_price  # never borrow money
    return int(min(shares_by_risk, shares_we_can_afford))


def loss_limit_hit(account, peak):
    """True when the account has fallen 15% or more from its highest value."""
    return account <= peak * (1 - MAX_ACCOUNT_LOSS)


if __name__ == "__main__":
    account = 10_000
    day = pd.Timestamp("2023-08-14")  # the last day of the older data
    prices = load_data().loc[:day]

    price = prices["Close"].iloc[-1]
    daily_range = average_range(prices).iloc[-1]
    stop = stop_price(price, daily_range)
    shares = position_size(account, price, stop)

    print(f"Example for {day.date()} with ${account:,}")
    print(f"SPY price:            ${price:.2f}")
    print(f"Average daily range:  ${daily_range:.2f}")
    print(f"Stop-loss price:      ${stop:.2f}")
    print(f"Shares to buy:        {shares} (costs ${shares * price:,.2f})")
    print(f"Loss if stopped out:  ${shares * (price - stop):.2f}")
    print(f"Stop trading below:   ${account * (1 - MAX_ACCOUNT_LOSS):,.2f}")
