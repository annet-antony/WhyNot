from datetime import datetime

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

def main():
    prices, scores = older_data()

    switches = factor_switches(prices, scores)
    switches.to_csv(backtest.REPORTS_FOLDER / "factor_switches.csv")
    log_switches(switches)
    print("Factor switches (older data only)")
    print(switches.astype(float).round(1).to_string())

    print("\nScramble test (takes a minute or two)")
    for name in FACTOR_NAMES:
        result = scramble_test(prices, scores, name)
        print(f"{name:<11} typical scrambled ${result['typical_scrambled']:,.0f}, "
              f"real one beats {result['real_beats']:.0f}% of copies", flush=True)


if __name__ == "__main__":
    main()