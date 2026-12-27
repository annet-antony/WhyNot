# WhyNot: one-page summary

**Five factors. One decision. Every reason shown.** WhyNot decides each day whether to buy, sell or stay out of SPY, and explains why, also on the days it does nothing.

## Design

Five factors each give +1, 0 or -1. A total of +2 or more buys, 0 or less sells or stays out, and +1 changes nothing. Decisions use the evening's prices and trades happen the next morning, with a 0.05% cost. Each trade plans to lose at most 1% of the account, using a stop-loss, and all trading stops after a 15% fall.

## Result

| | Final test, unseen data (2023 to 2026) | Older data (2015 to 2023) |
|---|---|---|
| WhyNot: $10,000 became | **$10,689** | $12,473 |
| Buy and hold: $10,000 became | **$17,448** | $25,413 |
| Average month (target 1%) | 0.17% | 0.24% |
| Win rate | 45% of 33 trades | 42% of 50 trades |
| Largest drop, WhyNot / buy and hold | -3.7% / -18.8% | -8.0% / -33.7% |

**WhyNot missed its target and lost to buy and hold in both tests.** Its falls were smaller, but it also earned less for each 1% of largest drop, so it was not a better deal for the risk. It did better only in the two years when SPY fell, 2018 and 2022.

## Why these five factors, and did each one help?

They were chosen before any profit result, because each asks a different question. On the older data I turned each one off, then gave each one its own scores on the wrong days, 40 times.

| Factor | Why I chose it | Result with it off (all five: $12,473) | Beat its wrong-day copies | Helped? |
|---|---|---|---|---|
| Trend | Long rises often continue | $11,454 | 78% | Probably |
| Volatility | Wild markets are riskier | $10,580 | 70% | Probably |
| Fear gap | Too much fear can mean a good price | $12,407 | 85% | Mixed |
| Bond market worry | Bond investors may notice trouble first | $13,809 | 32% | No |
| Market breadth | A rise led by a few giants is weaker | $13,942 | 32% | No |

I kept all five. Removing the weak ones after seeing the results would be fitting the rules to the past.

## Limits

- One product and two test periods, with only 83 trades. The confidence level uses very few trades: a score of 4 won only 1 of 7.
- On average, less than half of the account went into a trade, and WhyNot was out of the market about 4 days in 10. Its cash earned no interest, which makes its result look a little worse than real life.
- The overfitting meter is amber: 7 versions tried and 16 settings, and more settings mean more risk of luck.
- Luck test on the older trades: 9 out of 10 random versions ended between $9,866 and $16,164.

## What I left out and why

- **Pullback (RSI):** replaced by market breadth before any profit result, because it had an opinion on only 220 of 1,969 days.
- **Testing all 792 sets of five from 12 possible factors:** the best set would probably win by luck.
- **Live trading, more products and typing a strategy in plain English:** too much for the time.

## AI log, short version

AI (Claude) suggested the plan, the factors, the cut-offs and the risk values, and wrote the code. I chose between its suggestions, added the code for the factors, decision, backtest and checks step by step, ran the tests and asked for changes. AI wrote the data, risk, dashboard, final test and report files directly, and drafted these documents. It got things wrong, such as a pullback factor that rarely had an opinion and a date box that ignored typed dates. Details are in `AI_LOG.md`.
