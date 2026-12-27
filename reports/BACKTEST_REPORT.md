# WhyNot: backtest report

Product: SPY, daily prices. Start: $10,000 of pretend money in each test.

**Result: WhyNot missed its 1% monthly target and made less than buying and holding SPY in both
tests.** It fell less from its peaks, but it also earned less for each 1% of largest drop.

## How it was tested

- Decisions use prices up to the evening. Trades happen at the next morning's opening price.
- Every buy and every sell costs 0.05% of its value.
- If the market opens below the stop-loss, the trade sells at that lower opening price.
- The rules were fixed before the final test. The newest 30% was run once.
- Buy and hold buys on the second morning, pays the same cost and sells on the last day.
- Cash earns no interest in these tests.

## 1. Final test: the newest 30%, run once

15 August 2023 to 24 December 2026. The first and last year are not full years.

### Main results

|  | WhyNot | Buy and hold |
| --- | --- | --- |
| $10,000 became | $10,688.66 | $17,447.90 |
| Total profit | 6.9% | 74.5% |
| Average profit a year | 2.0% | 18.0% |
| Average profit a month | 0.17% | 1.39% |
| Months that made 1% or more | 9 of 41 | 24 of 41 |
| Largest drop | -3.7% | -18.8% |
| Yearly profit for each 1% of largest drop | 0.54 | 0.96 |

### Against the targets

|  | Target or limit | Result |  |
| --- | --- | --- | --- |
| Profit a month | 1% | 0.17% | **Missed** |
| Planned loss on one trade | about 1% at most | worst was -1.21% | **Slightly over** |
| Fall from the peak | stop at 15% | -3.7% | Kept |

A trade can lose a little more than 1%, because of the trading costs and because the market can
open below the stop-loss.

### Trades

|  | WhyNot |
| --- | --- |
| Trades | 33 |
| Win rate | 45% (15 of 33) |
| Average winning trade | $162.67 |
| Average losing trade | -$97.30 |
| Sold by the stop-loss | 15 times |

### Profit by year

| Year | WhyNot | Buy and hold |
| --- | --- | --- |
| 2023 | 2.84% | 8.19% |
| 2024 | 5.95% | 24.89% |
| 2025 | 0.97% | 17.72% |
| 2026 | -2.84% | 9.70% |

### WhyNot's profit by month, in percent

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2023 |  |  |  |  |  |  |  | 0.7 | -1.4 | 0.6 | 0.2 | 2.8 |
| 2024 | 1.0 | 3.3 | 1.2 | -2.2 | 1.7 | 0.3 | -1.2 | -1.3 | 1.8 | -0.4 | 2.5 | -0.7 |
| 2025 | 0.9 | -1.9 | -1.0 | 0.0 | 0.0 | 1.0 | 1.2 | 0.1 | 0.7 | -1.0 | 0.9 | 0.0 |
| 2026 | 0.5 | -0.3 | -1.7 | 0.3 | 1.6 | -1.6 | 0.5 | 0.9 | -1.9 | -0.5 | -0.6 | 0.0 |

### Buy and hold's profit by month, in percent

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2023 |  |  |  |  |  |  |  | 1.7 | -4.7 | -2.2 | 9.1 | 4.6 |
| 2024 | 1.6 | 5.2 | 3.3 | -4.0 | 5.1 | 3.5 | 1.2 | 2.3 | 2.1 | -0.9 | 6.0 | -2.4 |
| 2025 | 2.7 | -1.3 | -5.6 | -0.9 | 6.3 | 5.1 | 2.3 | 2.0 | 3.6 | 2.4 | 0.2 | 0.1 |
| 2026 | 1.5 | -0.9 | -4.9 | 10.5 | 5.3 | -1.0 | 0.0 | 2.7 | -0.3 | -0.9 | -3.0 | 1.3 |

## 2. Older data: the 70% used to build the system

16 October 2015 to 14 August 2023. The first and last year are not full years.

### Main results

|  | WhyNot | Buy and hold |
| --- | --- | --- |
| $10,000 became | $12,472.66 | $25,412.70 |
| Total profit | 24.7% | 154.1% |
| Average profit a year | 2.9% | 12.7% |
| Average profit a month | 0.24% | 1.00% |
| Months that made 1% or more | 25 of 95 | 53 of 95 |
| Largest drop | -8.0% | -33.7% |
| Yearly profit for each 1% of largest drop | 0.36 | 0.38 |

### Against the targets

|  | Target or limit | Result |  |
| --- | --- | --- | --- |
| Profit a month | 1% | 0.24% | **Missed** |
| Planned loss on one trade | about 1% at most | worst was -1.17% | **Slightly over** |
| Fall from the peak | stop at 15% | -8.0% | Kept |

A trade can lose a little more than 1%, because of the trading costs and because the market can
open below the stop-loss.

### Trades

|  | WhyNot |
| --- | --- |
| Trades | 50 |
| Win rate | 42% (21 of 50) |
| Average winning trade | $273.12 |
| Average losing trade | -$112.51 |
| Sold by the stop-loss | 24 times |

### Profit by year

| Year | WhyNot | Buy and hold |
| --- | --- | --- |
| 2015 | -1.04% | 1.23% |
| 2016 | 2.20% | 12.00% |
| 2017 | 14.50% | 21.71% |
| 2018 | 1.21% | -4.57% |
| 2019 | 0.55% | 31.22% |
| 2020 | 6.43% | 18.33% |
| 2021 | 1.78% | 28.73% |
| 2022 | -2.86% | -18.18% |
| 2023 | 0.59% | 18.00% |

### WhyNot's profit by month, in percent

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 |  |  |  |  |  |  |  |  |  | 0.0 | -1.0 | 0.0 |
| 2016 | 0.0 | 0.0 | 0.8 | 0.1 | 0.7 | -1.4 | -0.1 | 0.1 | -0.1 | -1.5 | 2.2 | 1.3 |
| 2017 | 1.1 | 2.5 | 0.6 | 0.7 | 1.0 | 0.5 | 1.5 | 0.0 | 1.2 | 1.6 | 2.1 | 0.8 |
| 2018 | 3.9 | -3.3 | -1.0 | -0.1 | 0.8 | 0.2 | 1.3 | 1.1 | 0.2 | -1.8 | 0.0 | 0.0 |
| 2019 | 0.0 | 0.0 | 0.2 | 1.0 | -2.1 | 0.0 | 0.1 | -2.2 | -0.4 | -0.4 | 2.4 | 1.9 |
| 2020 | 2.2 | 0.0 | 0.0 | 0.0 | 0.0 | -0.2 | -0.0 | 2.3 | -0.7 | -1.6 | 3.3 | 1.2 |
| 2021 | -0.3 | -0.2 | 0.2 | 1.7 | 0.2 | 1.0 | 0.8 | 1.5 | -2.4 | 1.7 | -2.1 | -0.3 |
| 2022 | -2.8 | 0.3 | 0.0 | -0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2023 | 0.2 | -0.2 | -1.3 | -0.5 | 0.0 | 1.8 | 1.5 | -1.0 |  |  |  |  |

### Buy and hold's profit by month, in percent

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 |  |  |  |  |  |  |  |  |  | 2.6 | 0.4 | -1.7 |
| 2016 | -5.0 | -0.1 | 6.7 | 0.4 | 1.7 | 0.3 | 3.6 | 0.1 | 0.0 | -1.7 | 3.7 | 2.0 |
| 2017 | 1.8 | 3.9 | 0.1 | 1.0 | 1.4 | 0.6 | 2.1 | 0.3 | 2.0 | 2.4 | 3.1 | 1.2 |
| 2018 | 5.6 | -3.6 | -2.7 | 0.5 | 2.4 | 0.6 | 3.7 | 3.2 | 0.6 | -6.9 | 1.9 | -8.8 |
| 2019 | 8.0 | 3.2 | 1.8 | 4.1 | -6.4 | 7.0 | 1.5 | -1.7 | 1.9 | 2.2 | 3.6 | 2.9 |
| 2020 | -0.0 | -7.9 | -12.5 | 12.7 | 4.8 | 1.8 | 5.9 | 7.0 | -3.7 | -2.5 | 10.9 | 3.7 |
| 2021 | -1.0 | 2.8 | 4.5 | 5.3 | 0.7 | 2.2 | 2.4 | 3.0 | -4.7 | 7.0 | -0.8 | 4.6 |
| 2022 | -5.3 | -3.0 | 3.8 | -8.8 | 0.2 | -8.2 | 9.2 | -4.1 | -9.2 | 8.1 | 5.6 | -5.8 |
| 2023 | 6.3 | -2.5 | 3.7 | 1.6 | 0.5 | 6.5 | 3.3 | -2.2 |  |  |  |  |

## Where the numbers come from

Every day and every trade, with its reason, is saved in this folder:
`final_days.csv` and `final_trades.csv` for the final test, `days.csv` and `trades.csv` for the
older data. `python -m whynot.report` writes this report again from those files.
