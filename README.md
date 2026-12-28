# WhyNot

A five-factor trading decision system for the Dumroo Hackathon 2026 (Problem 1).
It decides whether to buy, sell or stay out, and explains every decision, including the days it does not trade.

It uses past data only. No real money is involved.

**Result:** the system runs from start to finish, and its rules were tested once on data they had never seen. It missed its 1% monthly target and made less than simply holding SPY. See [the backtest report](reports/BACKTEST_REPORT.md) and [the one-page summary](ONE_PAGER.md).

## Setup (Windows)

You need [Python 3.13](https://www.python.org/downloads/), [Git](https://git-scm.com/downloads) and an internet connection.

1. Open PowerShell and get the code:

```powershell
git clone https://github.com/annet-antony/WhyNot.git
cd WhyNot
```

2. Install the tools:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

3. Download the prices from Yahoo Finance. The files are not in this repository because Yahoo's data is for personal use:

```powershell
.venv\Scripts\python -m whynot.data
```

On Mac or Linux, use `python3.13` instead of `py -3.13`, and `.venv/bin/python` instead of `.venv\Scripts\python`. This has only been tested on Windows.

## Run it

| Command | What it does |
|---|---|
| `.venv\Scripts\python -m streamlit run app.py` | Opens the dashboard in your browser. Press Ctrl+C in PowerShell to stop it |
| `.venv\Scripts\python -m whynot.backtest` | Runs the backtest on the older 70% of the data |
| `.venv\Scripts\python -m whynot.checks` | Factor switches, overfitting meter, confidence level and luck test. Add `scramble` at the end for one more factor test, which takes a minute or two |
| `.venv\Scripts\python -m whynot.final_test` | Shows the saved result of the final test. It was run once, so it does not run again |
| `.venv\Scripts\python -m whynot.report` | Writes the backtest report again from the saved results |

Yahoo adjusts old prices after each new dividend. If you download the data later, the results can differ by a few dollars.

## How it decides

- **Product:** SPY, a fund that tracks the US stock market, using daily prices from 2015
- **Decision:** each factor gives +1, 0 or -1. Buy at a total of +2 or more, sell or stay out at 0 or less, change nothing at +1
- **Risk:** plan to lose at most 1% of the account per trade, with a stop-loss 2 average daily ranges (ATR) below the buying price. Stop trading for good after a 15% fall from the peak
- **Target:** 1% profit a month
- **Testing:** built on the oldest 70% of the data. The newest 30% was run once, at the end

| Factor | Question it answers | +1 | -1 |
|---|---|---|---|
| Trend | Is SPY above its 200-day average? | Above | Below |
| Volatility | Is the market calm or wild? | Below 12% a year | Above 20% a year |
| Bond market worry | Over 20 days, are risky company bonds (HYG) beating safe government bonds (IEF)? | By more than 1% | Behind by more than 1% |
| Fear gap (bonus factor) | Is expected movement (VIX) far above what is really happening? | More than 8 points above | Below it |
| Market breadth | Over 20 days, is the average company (RSP) beating the giants that lead SPY? | By more than 1% | Behind by more than 1% |

## Files

| File | Job |
|---|---|
| `whynot/data.py` | Download, check and load the prices |
| `whynot/factors.py` | Score the five factors |
| `whynot/decision.py` | Make the decision and give the reason |
| `whynot/risk.py` | Position size, stop-loss, overall loss limit |
| `whynot/backtest.py` | Replay the past, with costs |
| `whynot/checks.py` | Factor switches, overfitting meter, confidence level, luck test |
| `whynot/final_test.py` | The single run on the newest 30% |
| `whynot/report.py` | Write the backtest report |
| `app.py` | The dashboard |
| `reports/` | The report, and every day and trade with its reason |
| `demo/` | The demo video and its script |
| `ONE_PAGER.md` | Design, limits and what was left out |
| `AI_LOG.md` | How AI was used |
