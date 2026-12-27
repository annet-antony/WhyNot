import numpy as np
import pandas as pd

from whynot.data import load_data

# rules for the factors
TREND_DAYS = 200
VOLATILITY_DAYS = 20
CALM, WILD = 12, 20            
BOND_DAYS = 20
BOND_MOVE = 1                  
FEAR_HIGH, FEAR_LOW = 8, 0     
BREADTH_DAYS = 20
BREADTH_MOVE = 1               # percent

def measure_factors(prices):
    """Work out the number behind each factor, using only prices up to that day."""
    close = prices["Close"]
    numbers = pd.DataFrame(index=prices.index)

    # Trend: how far the price is above (+) or below (-) its long-term average, in percent
    numbers["trend"] = (close / close.rolling(TREND_DAYS).mean() - 1) * 100

    # Volatility: how much SPY has really been moving, as a yearly percent
    daily_moves = close.pct_change()
    numbers["volatility"] = daily_moves.rolling(VOLATILITY_DAYS).std() * np.sqrt(252) * 100

    # Bond market worry: are risky bonds (HYG) beating safe bonds (IEF)?
    numbers["bonds"] = (prices["HYG"] / prices["IEF"]).pct_change(BOND_DAYS) * 100

    # Fear gap: the movement investors expect minus the movement that really happened
    numbers["fear_gap"] = prices["VIX"] - numbers["volatility"]

    # Market breadth: is the average company (RSP) beating the giants that lead SPY?
    numbers["breadth"] = (prices["RSP"] / close).pct_change(BREADTH_DAYS) * 100

    return numbers.dropna()  # the first 199 days have no 200-day average yet

def to_score(good, bad):
    """Give +1 on good days, -1 on bad days and 0 on the rest."""
    return good.astype(int) - bad.astype(int)


def score_factors(prices):
    """Return a table of +1, 0 or -1 for each factor, plus the total."""
    n = measure_factors(prices)
    scores = pd.DataFrame(index=n.index)
    scores["trend"] = to_score(good=n["trend"] > 0, bad=n["trend"] < 0)
    scores["volatility"] = to_score(good=n["volatility"] < CALM, bad=n["volatility"] > WILD)
    scores["bonds"] = to_score(good=n["bonds"] > BOND_MOVE, bad=n["bonds"] < -BOND_MOVE)
    scores["fear_gap"] = to_score(good=n["fear_gap"] > FEAR_HIGH, bad=n["fear_gap"] < FEAR_LOW)
    scores["breadth"] = to_score(good=n["breadth"] > BREADTH_MOVE, bad=n["breadth"] < -BREADTH_MOVE)
    scores["total"] = scores.sum(axis=1)
    return scores

if __name__ == "__main__":
    scores = score_factors(load_data())
    older = scores.iloc[: int(len(scores) * 0.7)]  # leave the newest 30% unseen
    print(older.tail())
    print()
    print(older.apply(lambda column: column.value_counts()).fillna(0).astype(int))