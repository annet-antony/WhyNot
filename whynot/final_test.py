"""The final test: one run on the newest 30% of days, which were never used before."""
import pandas as pd

from whynot import backtest, factors, risk
from whynot.data import load_data

SAVED_RESULT = backtest.REPORTS_FOLDER / "final_test.txt"


def newest_data():
    """Prices and scores for the newest 30% of days."""
    prices = load_data()
    scores = factors.score_factors(prices)
    scores = scores.iloc[int(len(scores) * backtest.OLDER_PART):]
    return prices, scores  # older prices stay in, because the average daily range looks back


def hold_account(prices):
    """What the account is worth each evening if we buy SPY on the second morning and keep it."""
    shares = backtest.START_MONEY / (prices["Open"].iloc[1] * (1 + backtest.COST))
    account = shares * prices["Close"]
    account.iloc[0] = backtest.START_MONEY           # the first day is still cash
    account.iloc[-1] *= 1 - backtest.COST            # sell at the end
    return account


def profit_by(days, period):
    """Profit in percent for each month ("M") or year ("Y"), for WhyNot and buy and hold."""
    ends = days[["account", "buy_and_hold"]].groupby(days.index.to_period(period)).last()
    starts = ends.shift(1).fillna(backtest.START_MONEY)
    return ((ends / starts - 1) * 100).round(2)


def describe(days, trades):
    """Write the results as text."""
    final, hold = days["account"].iloc[-1], days["buy_and_hold"].iloc[-1]
    months = profit_by(days, "M")["account"]
    length = (days.index[-1] - days.index[0]).days / 30.44
    average = ((final / backtest.START_MONEY) ** (1 / length) - 1) * 100
    reached = (months >= risk.MONTHLY_TARGET * 100).sum()
    lines = [
        f"FINAL TEST, newest data: {days.index[0].date()} to {days.index[-1].date()}",
        f"WhyNot:         ${backtest.START_MONEY:,} became ${final:,.2f}",
        f"Buy and hold:   ${backtest.START_MONEY:,} became ${hold:,.2f}",
        f"Largest drop:   WhyNot {backtest.largest_drop(days['account']):.1f}%, "
        f"buy and hold {backtest.largest_drop(days['buy_and_hold']):.1f}%",
        f"Average month:  {average:.2f}% (target {risk.MONTHLY_TARGET:.0%})",
        f"Target reached: {reached} of {len(months)} months",
        f"Trades:         {len(trades)}",
    ]
    if len(trades):
        lines += [f"Win rate:       {(trades['profit'] > 0).mean() * 100:.0f}%",
                  f"Stop-loss hit:  {(trades['sell_reason'] == 'Stop-loss hit').sum()} times"]
    return "\n".join(lines + ["", "Profit by year (%)", profit_by(days, "Y").to_string()])


def main():
    if SAVED_RESULT.exists():  # a second try would no longer be unseen data
        print("The final test was already run. This is the saved result:\n")
        print(SAVED_RESULT.read_text())
        return

    prices, scores = newest_data()
    days, trades = backtest.run_backtest(prices, scores)
    days["buy_and_hold"] = hold_account(prices.loc[scores.index])

    backtest.REPORTS_FOLDER.mkdir(exist_ok=True)
    days.to_csv(backtest.REPORTS_FOLDER / "final_days.csv")
    trades.to_csv(backtest.REPORTS_FOLDER / "final_trades.csv", index=False)
    profit_by(days, "M").to_csv(backtest.REPORTS_FOLDER / "final_months.csv")
    SAVED_RESULT.write_text(describe(days, trades))
    print(SAVED_RESULT.read_text())


if __name__ == "__main__":
    main()
