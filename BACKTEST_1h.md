# Backtest on recorded data

Windows with full data: **14** (~14.0 hours of trading). Size 10 contracts per trade. Fees included.

| Strategy | Trades | Win % | P&L ($) | $ per trade | Avg win / avg loss |
|---|---|---|---|---|---|
| momentum | 6 | 50% | -7.29 | -1.215 | +3.45 / -5.88 |
| late_favorite | 7 | 57% | -19.88 | -2.840 | +1.28 / -8.33 |
| fade | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |
| scalp (default settings) | 11 | 9% | -6.14 | -0.558 | +1.70 / -0.78 |
| fair_value (default) | 14 | 43% | +12.30 | +0.879 | +6.06 / -3.00 |

## Fair value: required edge, first half vs second half

| Edge | Start s | Train trades | Train win % | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|
| 0.00 | 30 | 7 | 71% | +2.621 | 7 | 86% | +3.448 |
| 0.00 | 60 | 7 | 71% | +2.621 | 7 | 71% | +2.020 |
| 0.00 | 120 | 7 | 57% | +0.978 | 7 | 86% | +3.448 |
| 0.03 | 30 | 7 | 86% | +3.893 | 7 | 71% | +2.177 |
| 0.03 | 60 | 7 | 86% | +3.893 | 7 | 71% | +2.162 |
| 0.03 | 120 | 7 | 86% | +3.893 | 7 | 71% | +2.034 |
| 0.06 | 30 | 7 | 71% | +2.895 | 7 | 71% | +2.407 |
| 0.06 | 60 | 7 | 71% | +2.895 | 7 | 71% | +2.407 |
| 0.06 | 120 | 7 | 71% | +2.895 | 7 | 71% | +2.407 |
| 0.10 | 30 | 7 | 29% | -0.739 | 6 | 100% | +5.100 |
| 0.10 | 60 | 7 | 29% | -0.739 | 6 | 100% | +5.100 |
| 0.10 | 120 | 7 | 29% | -0.739 | 6 | 100% | +5.100 |
| 0.15 | 30 | 5 | 40% | +1.051 | 4 | 75% | +4.231 |
| 0.15 | 60 | 5 | 40% | +1.051 | 4 | 75% | +4.231 |
| 0.15 | 120 | 5 | 40% | +1.051 | 4 | 75% | +4.231 |

## Scalp: best settings on first half, checked on second half

Train = first 7 windows, Test = last 7 windows.

| TP | SL | Candles | Min move % | Max px | Train trades | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|---|---|

**Rule:** trust a setting only if it is positive on BOTH halves with lots of trades. Few trades = luck.
