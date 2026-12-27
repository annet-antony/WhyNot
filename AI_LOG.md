# AI log

The brief asks what AI was used for, what it got wrong, and what was changed or rejected. Add a row whenever one of these happens.

| Date | What AI was used for | What it got wrong | What I changed or rejected |
|---|---|---|---|
| 27 Dec 2026 | Explained the brief and suggested the plan, factors and extra features | | |
| 27 Dec 2026 | Created the starting folders and files, with no trading code | | |
| 27 Dec 2026 | Wrote and ran `whynot/data.py`, which downloads and checks the prices | The first draft (`get_data.py`, never used) kept New York times for SPY and Chicago times for VIX, so the days would not have matched | The AI fixed it by keeping only the date |
| 27 Dec 2026 | Suggested the factor cut-offs and the code for the factors | Its pullback factor rarely had an opinion: 220 of 1,969 days | Questioned pullback and dropped it. Accepted the AI's suggestion of market breadth instead, before any profit results |
| 27 Dec 2026 | Wrote and checked `whynot/risk.py`, and suggested its starting values | | |
