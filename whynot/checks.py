from datetime import datetime
import sys
import numpy as np
import pandas as pd

from whynot import backtest, factors
from whynot.data import load_data
from whynot.decision import MEANINGS

FACTOR_NAMES = list(MEANINGS)  # trend, volatility, bonds, fear_gap, breadth
SCRAMBLES = 40                 # how many scrambled copies to try for each factor

def older_data():
    """Prices and scores for the oldest 70% of days. The rest stays unseen."""
    prices = load_data()
    scores = factors.score_factors(prices)
    scores = scores.iloc[: int(len(scores) * backtest.OLDER_PART)]
    return prices.loc[: scores.index[-1]], scores


def replace_factor(scores, name, new_values):
    """Copy the scores, change one factor and add up the total again."""
    changed = scores.copy()
    changed[name] = new_values
    changed["total"] = changed[FACTOR_NAMES].sum(axis=1)
    return changed

def summarise(prices, scores):
    """Run the backtest and keep the four numbers we want to compare."""
    days, trades = backtest.run_backtest(prices, scores)
    owned = days["action"].isin(["HOLD", "SELL"])  # evenings when we own SPY
    return {"final": days["account"].iloc[-1],
            "largest_drop": backtest.largest_drop(days["account"]),
            "days_owned": owned.mean() * 100,
            "trades": len(trades)}


def factor_switches(prices, scores):
    """Turn off one factor at a time and compare with all five."""
    results = {"all five": summarise(prices, scores)}
    for name in FACTOR_NAMES:
        results[f"{name} off"] = summarise(prices, replace_factor(scores, name, 0))
    return pd.DataFrame(results).T

def scramble_test(prices, scores, name):
    """Give one factor its own scores on the wrong days, many times.

    The factor still hands out exactly as many points, so the buy rule is as easy to reach.
    Only its timing is lost. If the real factor beats most copies, its timing was useful.
    """
    random = np.random.default_rng(1)  # a fixed start, so everyone gets the same answer
    shifts = random.integers(100, len(scores) - 100, SCRAMBLES)
    finals = [summarise(prices, replace_factor(scores, name, np.roll(scores[name], shift)))["final"]
              for shift in shifts]
    real = summarise(prices, scores)["final"]
    return {"typical_scrambled": np.median(finals),
            "real_beats": (real > np.array(finals)).mean() * 100}

def log_switches(table):
    """Record these runs too, so the overfitting meter can count them later."""
    log = table[["final"]].drop("all five").rename_axis("test").reset_index()
    log.insert(0, "time", datetime.now().isoformat(timespec="seconds"))
    path = backtest.REPORTS_FOLDER / "switch_log.csv"
    log.to_csv(path, mode="a", header=not path.exists(), index=False)

def light(count, amber_from, red_from):
    """Turn a count into a traffic light."""
    if count >= red_from:
        return "RED"
    return "AMBER" if count >= amber_from else "GREEN"


def overfitting_meter():
    """Count the versions tried and the settings used. More of either means more risk of luck.

    The limits come from QuantConnect's research guide.
    """
    runs = pd.read_csv(backtest.REPORTS_FOLDER / "run_log.csv")
    switches = pd.read_csv(backtest.REPORTS_FOLDER / "switch_log.csv").round(-1)  # to $10: new downloads differ by cents
    settings = runs.columns.drop(["time", "final_account", "cost", "MONTHLY_TARGET"])

    # Running the same version twice teaches us nothing new, so count each version once
    versions = (len(runs.drop_duplicates(subset=["cost", *settings]))
                + len(switches.drop_duplicates(subset=["test", "final"])))
    lights = [light(versions, 30, 70), light(len(settings), 10, 20)]
    overall = next(colour for colour in ["RED", "AMBER", "GREEN"] if colour in lights)
    return {"versions": versions, "versions_light": lights[0],
            "settings": len(settings), "settings_light": lights[1], "overall": overall}

def confidence_level(scores, trades):
    """For each total score that led to a buy, count how many of those trades made money."""
    evening_before = scores["total"].shift(1)  # we buy the morning after the decision
    score = trades["buy_date"].map(evening_before).astype(int).rename("score")
    won = trades["profit"] > 0
    table = won.groupby(score).agg(won="sum", trades="count")
    table["win_rate"] = table["won"] / table["trades"] * 100
    return table

def luck_test(trades, start_money=backtest.START_MONEY, tries=1000):
    """Draw the same number of trades at random, 1,000 times, and see how much results vary.

    A trade can be drawn twice or not at all, as if the past had gone a little differently.
    """
    account_before = start_money + trades["profit"].cumsum().shift(1, fill_value=0)
    growth = (1 + trades["profit"] / account_before).to_numpy()  # 1.02 means the account grew 2%

    random = np.random.default_rng(1)  # a fixed start, so everyone gets the same answer
    picks = random.choice(growth, size=(tries, len(growth)))
    accounts = start_money * np.cumprod(picks, axis=1)
    peaks = np.maximum(np.maximum.accumulate(accounts, axis=1), start_money)
    return pd.DataFrame({"final": accounts[:, -1],
                         "largest_drop": (accounts / peaks - 1).min(axis=1) * 100})

def print_scramble_test(prices, scores):
    print("\nScramble test (takes a minute or two)")
    for name in FACTOR_NAMES:
        result = scramble_test(prices, scores, name)
        print(f"{name:<11} typical scrambled ${result['typical_scrambled']:,.0f}, "
              f"real one beats {result['real_beats']:.0f}% of copies", flush=True)


def main():
    prices, scores = older_data()
    _, trades = backtest.run_backtest(prices, scores)

    switches = factor_switches(prices, scores)
    switches.to_csv(backtest.REPORTS_FOLDER / "factor_switches.csv")
    log_switches(switches)
    print("Factor switches (older data only)")
    print(switches.astype(float).round(1).to_string())

    meter = overfitting_meter()
    print(f"\nOverfitting meter: {meter['overall']}")
    print(f"Versions tried: {meter['versions']} ({meter['versions_light']})")
    print(f"Settings used:  {meter['settings']} ({meter['settings_light']})")

    print("\nConfidence level (past trades by total score when we bought)")
    for score, row in confidence_level(scores, trades).iterrows():
        print(f"Score {score}: {row['won']:.0f} of {row['trades']:.0f} made money "
              f"({row['win_rate']:.0f}%)")

    luck = luck_test(trades)
    low, middle, high = luck["final"].quantile([0.05, 0.5, 0.95])
    print("\nLuck test (1,000 random versions of the past)")
    print(f"Typical result:     ${middle:,.0f}")
    print(f"9 out of 10 fall between ${low:,.0f} and ${high:,.0f}")
    print(f"Lost money in:      {(luck['final'] < backtest.START_MONEY).mean() * 100:.0f}% of versions")
    print(f"Typical worst drop: {luck['largest_drop'].median():.1f}%")
    print(f"Bad-luck drop:      {luck['largest_drop'].quantile(0.05):.1f}% (1 in 20 were worse)")

    if "scramble" in sys.argv:
        print_scramble_test(prices, scores)


if __name__ == "__main__":
    main()