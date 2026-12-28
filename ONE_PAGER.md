# One page summary: design, limits, what I left out and AI log

## Design

Five factors each give +1, 0 or -1, and the total gives one decision with its reason. Decisions use evening prices and trades happen the next morning, with costs. Position size, a stop-loss and a 15% overall limit control the risk. The rules were fixed before one final test on unseen data.

## Why these five factors

| Factor | Why I chose it | Result with it off (all five: $12,473) | Beat its wrong-day copies | Helped? |
|---|---|---|---|---|
| Trend | Long rises often continue | $11,454 | 78% | Probably |
| Volatility | Wild markets are riskier | $10,580 | 70% | Probably |
| Fear gap | Too much fear can mean a good price | $12,407 | 85% | Mixed |
| Bond market worry | Bond investors may notice trouble first | $13,809 | 32% | No |
| Market breadth | A rise led by a few giants is weaker | $13,942 | 32% | No |

## Limits

- One product and two test periods, with only 83 trades. A total score of 4 won only 1 of 7 trades, so a higher score did not mean a better trade.
- On average, less than half of the account went into a trade, and on the older data WhyNot was out of the market about 4 days in 10. Its cash earned no interest, which makes its result look a little worse than real life.
- The overfitting meter is amber: 7 versions tried and 16 settings.
- In the luck test on the older trades, 9 out of 10 random versions ended between $9,866 and $16,164, and 6% lost money.

## What I left out and why

- Pullback (RSI): replaced by market breadth before any profit result, because it had an opinion on only 220 of 1,969 days.
- Testing all 792 sets of five from 12 possible factors: the best set would probably win by luck.
- Live trading, more products and typing a strategy in plain English: too much for the time.

## AI log

What I used AI (Claude) for:  it suggested the how to do plan, what are the factors need to be consider, cut
offs and risk values, and debugging the code. I added the factors, decision, backtest and checks code step 
by step and ran it. 

| What AI got wrong | What I changed or rejected |
|---|---|
| Its pullback factor rarely had an opinion | Questioned it, dropped it and accepted market breadth instead |
| It was about to compare all 792 sets of factors | Stopped it before anything was tested |
| It started writing the backtest file itself. Its first draft also bought 24 shares where the rules said 25, which AI found and fixed | Asked to add the code myself, step by step |
| Its first data draft mixed New York and Chicago times, so days would not have matched. AI fixed it | Nothing to change |
| One version it tried was not counted at first | It is now counted, so the meter shows 7 versions |
| The dashboard copied the layout of my picture, with tabs and a long trade list | Asked for one page, only the colours and no trade list |
| Typed dates were ignored on the dashboard, and its own test missed that | Found that the page did not change. AI replaced the date box with Year, Month and Day lists |

I also kept all five factors after two did not help, and changed no rules after the final test. The full log is in `AI_LOG.md`.
