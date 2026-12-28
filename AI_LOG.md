# AI log

AI used: Claude. The brief asks what AI was used for, what it got wrong, and what was changed or rejected.

## Who wrote the code

| Part | How it was made |
|---|---|
| `factors.py`, `decision.py`, `backtest.py`, `checks.py`, `data.py`, `risk.py` | AI explained me how to write the code and plan. I added it to the files step by step and ran it. Initially I choosed bond factor which I found later that it is not having much effect. AI made the breadth swap directly in the files |
| `app.py`, `final_test.py`, `report.py` | AI created the front end of the dashboard and tested. |


## What happened



| What AI was used for | What it got wrong | What I changed or rejected |
|---|---|---|
| Explained the brief and suggested the plan, factors and extra features | | Chose SPY, the name WhyNot and all five extra features |
| explained how to get data, and which columns needed | The first draft kept New York times for SPY and Chicago times for VIX, so the days would not have matched. AI fixed it by keeping only the date | |
| Suggested the factors, their cut-offs and the code | Its pullback factor had an opinion on only 220 of 1,969 days | Questioned pullback and dropped it. Accepted AI's suggestion of market breadth, before any profit result |
| Was about to compare all 792 sets of five from 12 factors | The best set would partly win by luck | Stopped it before anything was tested, and kept the five factors |
| Suggested the risk values and explain the code blocks of  `risk.py` | | Confirmed the four values before seeing a result |
| Wrote the backtest code | It started writing the file itself. Its first draft also bought 24 shares where the rules said 25. AI found that with a small test and fixed it | Asked to add the code myself, step by step |
| Wrote the factor switches and other checks | They showed that bonds and breadth did not help | Kept all five factors and reported this |
| Tried one version (bonds and breadth both off) while testing the dashboard | It was not counted at first | It is now in the log, so the meter shows 7 versions |
| Wrote the dashboard | It copied the layout of my picture, used tabs and showed a long trade list | Asked for one page, only the colours from my picture and no trade list |
| Gave steps to start the dashboard | The steps included a question asking for an email address | Asked for the dashboard to open directly |
| Tested the dashboard's date box | It tested by clicking, and missed that typed dates were ignored until you clicked somewhere else | Found that the page did not change. AI replaced the box with Year, Month and Day lists |

