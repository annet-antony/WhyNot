# WhyNot

A five-factor trading decision system for the Dumroo Hackathon 2026 (Problem 1).
It decides whether to buy, sell or stay out, and explains every decision, including the days it does not trade.

It uses past data only. No real money is involved.

**Status:** steps 1 to 4 work (data, factors, decision, risk rules). The backtest comes next.

## Setup

1. Install Python 3.13.
2. Open a terminal in this folder and run:

```
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

3. Download the SPY and VIX prices from Yahoo Finance:

```
.venv\Scripts\python -m whynot.data
```

This saves `spy.csv` and `vix.csv` in the `data` folder. SPY prices are adjusted for dividends and splits.

## Draft plan

The product and the five factors are settled. The other choices are a starting point and can still change.

- **Product (settled):** SPY, a fund that tracks the US stock market, using daily prices from 2015
- **Decision:** add up the five scores. Buy at +2 or more, sell or stay out at 0 or less, change nothing at +1
- **Risk:** at most 1% of the account per trade, a stop-loss 2 average daily ranges (ATR) below the buying price, and stop trading for good after a 15% fall from the peak
- **Target:** 1% profit a month
- **Testing:** build on the oldest 70% of the data. Run the newest 30% once, at the end

| Factor | Question it answers |
|---|---|
| Trend | Is the price above its 200-day average? |
| Volatility | Is the market calm or wild? |
| Bond market worry | Are risky company bonds (HYG) doing better or worse than safe government bonds (IEF)? |
| Fear gap (bonus factor) | Is expected volatility (VIX) far above what is actually happening? |
| Market breadth | Are most companies rising (RSP), or only the giants that lead SPY? |

**Changed on 27 Dec, before any profit results:** market breadth replaced pullback (RSI). In the older 70% of the data, pullback gave an opinion on only 220 of 1,969 days, and 186 of those only said that SPY had risen too quickly.

## Files

| File | Job | Build step |
|---|---|---|
| `whynot/data.py` | Get and clean past prices | 1 |
| `whynot/factors.py` | Score the five factors | 2 |
| `whynot/decision.py` | Make the decision and give the reason ("Why not?" panel) | 3 |
| `whynot/risk.py` | Position size, stop-loss, overall loss limit | 4 |
| `whynot/backtest.py` | Replay the past, with costs | 5 |
| `whynot/checks.py` | Factor switches, overfitting meter, confidence level, luck test | 6 to 9 |
| `app.py` | Dashboard | 10 |
| `whynot/report.py` | Results and charts | 12 |
| `data/` | Downloaded prices | |
| `reports/` | Backtest report | |
| `ONE_PAGER.md` | Design, limits and what was left out | 12 |
| `AI_LOG.md` | How AI was used | all |

Step 11 is the single final run on the unseen data.
"# WhyNot" 
