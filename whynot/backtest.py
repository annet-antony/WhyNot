from datetime import datetime
from pathlib import Path

import pandas as pd

from whynot import decision, factors, risk
from whynot.data import load_data

START_MONEY = 10_000
COST = 0.0005      # 0.05% of the trade's value, paid on every buy and every sell
OLDER_PART = 0.7   # the oldest 70% of days; the rest stays unseen until the final test
REPORTS_FOLDER = Path(__file__).parent.parent / "reports"

def buy(cash, price, daily_range, date, reason):
    """Buy at the opening price. Returns the new trade, or None if we can't afford a share."""
    stop = risk.stop_price(price, daily_range)
    shares = risk.position_size(cash, price, stop)
    shares = min(shares, int(cash / (price * (1 + COST))))  # keep enough to pay the cost
    if shares == 0:
        return None
    return {"buy_date": date, "buy_price": price, "shares": shares, "stop": stop,
            "paid": shares * price * (1 + COST), "buy_reason": reason}

def sell(trade, price, date, reason):
    """Complete a trade: add the selling details and the profit after costs."""
    received = trade["shares"] * price * (1 - COST)
    return {**trade, "sell_date": date, "sell_price": price, "received": received,
            "profit": received - trade["paid"], "sell_reason": reason}

def run_backtest(prices, scores, start_money=START_MONEY):
    """Go through the days in order. Returns a table of days and a table of trades."""
    daily_range = risk.average_range(prices)
    cash, peak = start_money, start_money
    trade = None         # the trade we are in now, if any
    order = None         # what last night's decision told us to do this morning
    order_reason = ""
    stopped = False      # True once the 15% overall limit is hit
    days, trades = [], []

    for date in scores.index:
        today = prices.loc[date]

        # 1. Morning: carry out last night's order at the opening price
        if order == "BUY":
            trade = buy(cash, today["Open"], range_last_night, date, order_reason)
            if trade:
                cash -= trade["paid"]
        elif order == "SELL":
            trades.append(sell(trade, today["Open"], date, order_reason))
            cash += trades[-1]["received"]
            trade = None

        # 2. During the day: sell if the price touches the stop-loss.
        #    If the market opened below the stop, we only get the lower opening price.
        if trade and today["Low"] <= trade["stop"]:
            price = min(today["Open"], trade["stop"])
            trades.append(sell(trade, price, date, "Stop-loss hit"))
            cash += trades[-1]["received"]
            trade = None

        # 3. Evening: value the account and check the overall loss limit
        account = cash + (trade["shares"] * today["Close"] if trade else 0)
        peak = max(peak, account)
        stopped = stopped or risk.loss_limit_hit(account, peak)

        # 4. Evening: decide what to do tomorrow morning
        holding = trade is not None
        if stopped:
            action = "SELL" if holding else "STAY OUT"
            reason = "Trading stopped: the account fell 15% from its peak."
        else:
            action = decision.make_decision(scores.loc[date, "total"], holding)
            reason = decision.explain(scores.loc[date], action)
        order = action if action in ("BUY", "SELL") else None
        order_reason = reason
        range_last_night = daily_range.loc[date]
        days.append({"Date": date, "account": account, "action": action, "reason": reason})

    # Close any open trade at the last price, so every trade has a result
    if trade:
        trades.append(sell(trade, today["Close"], date, "End of the test"))
        days[-1]["account"] = cash + trades[-1]["received"]

    return pd.DataFrame(days).set_index("Date"), pd.DataFrame(trades)

def buy_and_hold(prices, start_money=START_MONEY):
    """The simple alternative: buy SPY on the second morning, keep it and sell on the last day."""
    growth = prices["Close"].iloc[-1] / prices["Open"].iloc[1]
    return start_money * growth * (1 - COST) / (1 + COST)


def largest_drop(account):
    """The biggest fall from a peak, as a percent."""
    return ((account / account.cummax()) - 1).min() * 100

def log_run(final_account):
    """Record every run and its settings, so the overfitting meter can count them later."""
    settings = {name: value for module in (factors, decision, risk)
                for name, value in vars(module).items()
                if name.isupper() and isinstance(value, (int, float))}
    row = pd.DataFrame([{"time": datetime.now().isoformat(timespec="seconds"),
                         "final_account": round(final_account, 2), "cost": COST, **settings}])
    path = REPORTS_FOLDER / "run_log.csv"
    row.to_csv(path, mode="a", header=not path.exists(), index=False)

def main():
    prices = load_data()
    scores = factors.score_factors(prices)
    older = scores.iloc[: int(len(scores) * OLDER_PART)]  # leave the newest 30% unseen
    older_prices = prices.loc[older.index]

    days, trades = run_backtest(prices.loc[: older.index[-1]], older)
    final = days["account"].iloc[-1]
    hold = buy_and_hold(older_prices)

    REPORTS_FOLDER.mkdir(exist_ok=True)
    days.to_csv(REPORTS_FOLDER / "days.csv")
    trades.to_csv(REPORTS_FOLDER / "trades.csv", index=False)
    log_run(final)

    print(f"Older data only: {older.index[0].date()} to {older.index[-1].date()}")
    print(f"WhyNot:         ${START_MONEY:,} became ${final:,.2f}")
    print(f"Buy and hold:   ${START_MONEY:,} became ${hold:,.2f}")
    print(f"Largest drop:   WhyNot {largest_drop(days['account']):.1f}%, "
          f"buy and hold {largest_drop(older_prices['Close']):.1f}%")
    print(f"Trades:         {len(trades)}")
    if len(trades):
        print(f"Win rate:       {(trades['profit'] > 0).mean() * 100:.0f}%")
        print(f"Stop-loss hit:  {(trades['sell_reason'] == 'Stop-loss hit').sum()} times")


if __name__ == "__main__":
    main()