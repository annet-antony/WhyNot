"""Step 12: write the backtest report from the saved results. It runs no new tests."""
import pandas as pd

from whynot import backtest, final_test, risk
from whynot.data import load_data

REPORT = backtest.REPORTS_FOLDER / "BACKTEST_REPORT.md"
NAMES = {"account": "WhyNot", "buy_and_hold": "Buy and hold"}


def load_run(prices, prefix=""):
    """Read one saved run and add what buy and hold was worth on the same days."""
    folder = backtest.REPORTS_FOLDER
    days = pd.read_csv(folder / f"{prefix}days.csv", index_col="Date", parse_dates=True)
    trades = pd.read_csv(folder / f"{prefix}trades.csv", parse_dates=["buy_date", "sell_date"])
    days["buy_and_hold"] = final_test.hold_account(prices.loc[days.index])
    return days, trades


def table(rows, header):
    """Turn a list of rows into a Markdown table."""
    lines = [header, ["---"] * len(header), *rows]
    return "\n".join("| " + " | ".join(str(cell) for cell in line) + " |" for line in lines)


def main_numbers(days):
    """The main results for WhyNot and buy and hold, side by side."""
    years = (days.index[-1] - days.index[0]).days / 365.25
    columns = []
    for name in NAMES:
        growth = days[name].iloc[-1] / backtest.START_MONEY
        yearly = (growth ** (1 / years) - 1) * 100
        drop = backtest.largest_drop(days[name])
        months = final_test.profit_by(days, "M")[name]
        columns.append([f"${days[name].iloc[-1]:,.2f}", f"{(growth - 1) * 100:.1f}%",
                        f"{yearly:.1f}%", f"{(growth ** (1 / (years * 12)) - 1) * 100:.2f}%",
                        f"{(months >= risk.MONTHLY_TARGET * 100).sum()} of {len(months)}",
                        f"{drop:.1f}%", f"{yearly / -drop:.2f}"])
    labels = [f"${backtest.START_MONEY:,} became", "Total profit", "Average profit a year",
              "Average profit a month", "Months that made 1% or more", "Largest drop",
              "Yearly profit for each 1% of largest drop"]
    return table(zip(labels, *columns), ["", *NAMES.values()])


def against_targets(days, trades):
    """Compare the results with the target and limits chosen before testing."""
    months = (days.index[-1] - days.index[0]).days / 30.44
    average = ((days["account"].iloc[-1] / backtest.START_MONEY) ** (1 / months) - 1) * 100
    account_before = backtest.START_MONEY + trades["profit"].cumsum().shift(1, fill_value=0)
    worst = (trades["profit"] / account_before).min() * 100
    drop = backtest.largest_drop(days["account"])
    return table([
        ["Profit a month", f"{risk.MONTHLY_TARGET:.0%}", f"{average:.2f}%",
         "Reached" if average >= risk.MONTHLY_TARGET * 100 else "**Missed**"],
        ["Planned loss on one trade", f"about {risk.RISK_PER_TRADE:.0%} at most",
         f"worst was {worst:.2f}%", "Kept" if worst >= -risk.RISK_PER_TRADE * 100 else "**Slightly over**"],
        ["Fall from the peak", f"stop at {risk.MAX_ACCOUNT_LOSS:.0%}", f"{drop:.1f}%",
         "Kept" if drop > -risk.MAX_ACCOUNT_LOSS * 100 else "**Limit hit**"],
    ], ["", "Target or limit", "Result", ""])


def trade_numbers(trades):
    won = trades["profit"] > 0
    stops = (trades["sell_reason"] == "Stop-loss hit").sum()
    return table([
        ["Trades", len(trades)],
        ["Win rate", f"{won.mean() * 100:.0f}% ({won.sum()} of {len(trades)})"],
        ["Average winning trade", f"${trades.loc[won, 'profit'].mean():,.2f}"],
        ["Average losing trade", f"-${-trades.loc[~won, 'profit'].mean():,.2f}"],
        ["Sold by the stop-loss", f"{stops} times"],
    ], ["", "WhyNot"])


def profit_by_year(days):
    years = final_test.profit_by(days, "Y")
    rows = [[year, f"{row['account']:.2f}%", f"{row['buy_and_hold']:.2f}%"]
            for year, row in years.iterrows()]
    return table(rows, ["Year", *NAMES.values()])


def profit_by_month(days, name):
    """One row for each year and one column for each month."""
    months = final_test.profit_by(days, "M")[name]
    rows = [[year] + [f"{months[key]:.1f}" if (key := pd.Period(year=year, month=month, freq="M"))
                      in months.index else "" for month in range(1, 13)]
            for year in sorted(set(months.index.year))]
    return table(rows, ["Year", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])


def write_section(title, days, trades):
    """Everything about one of the two tests."""
    start, end = (f"{day.day} {day:%B %Y}" for day in (days.index[0], days.index[-1]))
    return f"""## {title}

{start} to {end}. The first and last year are not full years.

### Main results

{main_numbers(days)}

### Against the targets

{against_targets(days, trades)}

A trade can lose a little more than 1%, because of the trading costs and because the market can
open below the stop-loss.

### Trades

{trade_numbers(trades)}

### Profit by year

{profit_by_year(days)}

### WhyNot's profit by month, in percent

{profit_by_month(days, "account")}

### Buy and hold's profit by month, in percent

{profit_by_month(days, "buy_and_hold")}
"""


def main():
    prices = load_data()
    final = write_section("1. Final test: the newest 30%, run once", *load_run(prices, "final_"))
    older = write_section("2. Older data: the 70% used to build the system", *load_run(prices))
    REPORT.write_text(f"""# WhyNot: backtest report

Product: SPY, daily prices. Start: ${backtest.START_MONEY:,} of pretend money in each test.

**Result: WhyNot missed its 1% monthly target and made less than buying and holding SPY in both
tests.** It fell less from its peaks, but it also earned less for each 1% of largest drop.

## How it was tested

- Decisions use prices up to the evening. Trades happen at the next morning's opening price.
- Every buy and every sell costs {backtest.COST:.2%} of its value.
- If the market opens below the stop-loss, the trade sells at that lower opening price.
- The rules were fixed before the final test. The newest 30% was run once.
- Buy and hold buys on the second morning, pays the same cost and sells on the last day.
- Cash earns no interest in these tests.

{final}
{older}
## Where the numbers come from

Every day and every trade, with its reason, is saved in this folder:
`final_days.csv` and `final_trades.csv` for the final test, `days.csv` and `trades.csv` for the
older data. `python -m whynot.report` writes this report again from those files.
""", encoding="utf-8")
    print(f"Saved {REPORT}")


if __name__ == "__main__":
    main()
