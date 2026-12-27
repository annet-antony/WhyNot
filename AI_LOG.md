# AI log

AI used: Claude. The brief asks what AI was used for, what it got wrong, and what was changed or rejected.

## Who wrote the code

| Part | How it was made |
|---|---|
| `factors.py`, `decision.py`, `backtest.py`, `checks.py` | AI wrote the code and explained it. I added it to the files step by step and ran it. AI made the breadth swap directly in the files |
| `data.py`, `risk.py`, `app.py`, `final_test.py`, `report.py` | AI wrote them directly in the project |
| `README.md`, `ONE_PAGER.md`, `AI_LOG.md` | AI wrote the first drafts |

## What happened

Everything below happened on 27 December 2026.

| What AI was used for | What it got wrong | What I changed or rejected |
|---|---|---|
| Explained the brief and suggested the plan, factors and extra features | | Chose SPY, the name WhyNot and all five extra features |
| Wrote `data.py`, which downloads and checks the prices | The first draft kept New York times for SPY and Chicago times for VIX, so the days would not have matched. AI fixed it by keeping only the date | |
| Suggested the factors, their cut-offs and the code | Its pullback factor had an opinion on only 220 of 1,969 days | Questioned pullback and dropped it. Accepted AI's suggestion of market breadth, before any profit result |
| Was about to compare all 792 sets of five from 12 factors | The best set would partly win by luck | Stopped it before anything was tested, and kept the five factors |
| Suggested the risk values and wrote `risk.py` | | Confirmed the four values before seeing a result |
| Wrote the backtest code | It started writing the file itself. Its first draft also bought 24 shares where the rules said 25. AI found that with a small test and fixed it | Asked to add the code myself, step by step |
| Wrote the factor switches and other checks | They showed that bonds and breadth did not help | Kept all five factors and reported this |
| Tried one version (bonds and breadth both off) while testing the dashboard | It was not counted at first | It is now in the log, so the meter shows 7 versions |
| Wrote the dashboard | It copied the layout of my picture, used tabs and showed a long trade list | Asked for one page, only the colours from my picture and no trade list |
| Gave steps to start the dashboard | The steps included a question asking for an email address | Asked for the dashboard to open directly |
| Tested the dashboard's date box | It tested by clicking, and missed that typed dates were ignored until you clicked somewhere else | Found that the page did not change. AI replaced the box with Year, Month and Day lists |
| Wrote the final test | | Ran it once and changed no rules afterwards |
| Wrote the report code and drafted the documents | | |
