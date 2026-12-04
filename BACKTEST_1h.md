# Backtest on recorded data

Windows with full data: **9** (~9.0 hours of trading). Size 10 contracts per trade. Fees included.

| Strategy | Trades | Win % | P&L ($) | $ per trade | Avg win / avg loss |
|---|---|---|---|---|---|
| momentum | 4 | 50% | -4.80 | -1.199 | +3.60 / -6.00 |
| late_favorite | 3 | 67% | -4.59 | -1.531 | +1.77 / -8.13 |
| fade | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |
| scalp (default settings) | 7 | 14% | -3.87 | -0.553 | +1.70 / -0.93 |
| fair_value (default) | 9 | 44% | +10.33 | +1.147 | +6.28 / -2.96 |

## Fair value: required edge, first half vs second half

| Edge | Start s | Train trades | Train win % | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|
| 0.00 | 30 | 4 | 100% | +5.651 | 5 | 60% | +0.968 |
| 0.00 | 60 | 4 | 100% | +5.651 | 5 | 60% | +0.869 |
| 0.00 | 120 | 4 | 100% | +5.651 | 5 | 40% | -1.371 |
| 0.03 | 30 | 4 | 100% | +5.251 | 5 | 80% | +3.089 |
| 0.03 | 60 | 4 | 100% | +5.251 | 5 | 80% | +3.109 |
| 0.03 | 120 | 4 | 100% | +5.251 | 5 | 80% | +2.909 |
| 0.06 | 30 | 4 | 75% | +3.579 | 5 | 80% | +2.890 |
| 0.06 | 60 | 4 | 75% | +3.579 | 5 | 80% | +2.890 |
| 0.06 | 120 | 4 | 75% | +3.579 | 5 | 80% | +2.890 |
| 0.10 | 30 | 4 | 25% | -0.364 | 5 | 60% | +0.977 |
| 0.10 | 60 | 4 | 25% | -0.364 | 5 | 60% | +0.977 |
| 0.10 | 120 | 4 | 25% | -0.364 | 5 | 60% | +0.977 |
| 0.15 | 30 | 2 | 50% | +3.373 | 5 | 40% | +0.464 |
| 0.15 | 60 | 2 | 50% | +3.373 | 5 | 40% | +0.464 |
| 0.15 | 120 | 2 | 50% | +3.373 | 5 | 40% | +0.464 |

## Scalp: best settings on first half, checked on second half

Train = first 4 windows, Test = last 5 windows.

| TP | SL | Candles | Min move % | Max px | Train trades | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|---|---|

**Rule:** trust a setting only if it is positive on BOTH halves with lots of trades. Few trades = luck.
