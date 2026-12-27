"""Step 3: turn the scores into buy, sell or stay out, with the reason (the "Why not?" panel)."""
import pandas as pd

from whynot.data import load_data
from whynot.factors import score_factors

BUY_AT = 2   # buy when the total is this or more
SELL_AT = 0  # sell, or stay out, when the total is this or less

# What each score means in plain words
MEANINGS = {
    "trend": {1: "the long-term trend is up", -1: "the long-term trend is down"},
    "volatility": {1: "the market is calm", -1: "the market is wild"},
    "bonds": {1: "bond investors are confident", -1: "bond investors are worried"},
    "fear_gap": {1: "fear looks overdone", -1: "fear looks too low"},
    "breadth": {1: "most companies are joining in", -1: "only a few giants are leading"},
}


def make_decision(total, holding):
    """Choose what to do, from today's total and whether we already own SPY."""
    if holding:
        return "SELL" if total <= SELL_AT else "HOLD"
    return "BUY" if total >= BUY_AT else "STAY OUT"


def explain(day, action):
    """Write the reason for one day's decision."""
    good = [words[1] for factor, words in MEANINGS.items() if day[factor] == 1]
    bad = [words[-1] for factor, words in MEANINGS.items() if day[factor] == -1]

    reason = f"Total {day['total']}."
    if good:
        reason += f" Good: {', '.join(good)}."
    if bad:
        reason += f" Bad: {', '.join(bad)}."
    if action == "STAY OUT":
        missing = BUY_AT - day["total"]
        reason += f" Needs {missing} more point{'s' if missing > 1 else ''} to buy."
    return reason


def decide_every_day(scores):
    """Go through the days in order and record each decision with its reason."""
    holding = False
    rows = []
    for date, day in scores.iterrows():
        action = make_decision(day["total"], holding)
        rows.append({"Date": date, "action": action, "reason": explain(day, action)})
        if action == "BUY":
            holding = True
        elif action == "SELL":
            holding = False
    return pd.DataFrame(rows).set_index("Date")


if __name__ == "__main__":
    scores = score_factors(load_data())
    older = scores.iloc[: int(len(scores) * 0.7)]  # leave the newest 30% unseen
    decisions = decide_every_day(older)

    print(decisions["action"].value_counts())
    for action in ["BUY", "HOLD", "SELL", "STAY OUT"]:
        latest = decisions[decisions["action"] == action].iloc[-1]
        print(f"\n{latest.name.date()} {action}\n{latest['reason']}")
