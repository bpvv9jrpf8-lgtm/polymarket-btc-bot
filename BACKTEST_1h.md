# Backtest on recorded data

Windows with full data: **4** (~4.0 hours of trading). Size 10 contracts per trade. Fees included.

| Strategy | Trades | Win % | P&L ($) | $ per trade | Avg win / avg loss |
|---|---|---|---|---|---|
| momentum | 2 | 50% | -3.19 | -1.597 | +2.96 / -6.15 |
| late_favorite | 2 | 50% | -6.36 | -3.181 | +1.77 / -8.13 |
| fade | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |
| scalp (default settings) | 3 | 0% | -2.18 | -0.728 | +0.00 / -0.73 |
| fair_value (default) | 4 | 50% | +6.83 | +1.707 | +6.91 / -3.50 |

## Fair value: required edge, first half vs second half

| Edge | Start s | Train trades | Train win % | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|
| 0.00 | 30 | 2 | 100% | +5.148 | 2 | 100% | +6.153 |
| 0.00 | 60 | 2 | 100% | +5.148 | 2 | 100% | +6.153 |
| 0.00 | 120 | 2 | 100% | +5.148 | 2 | 100% | +6.153 |
| 0.03 | 30 | 2 | 100% | +4.748 | 2 | 100% | +5.753 |
| 0.03 | 60 | 2 | 100% | +4.748 | 2 | 100% | +5.753 |
| 0.03 | 120 | 2 | 100% | +4.748 | 2 | 100% | +5.753 |
| 0.06 | 30 | 2 | 100% | +4.949 | 2 | 50% | +2.208 |
| 0.06 | 60 | 2 | 100% | +4.949 | 2 | 50% | +2.208 |
| 0.06 | 120 | 2 | 100% | +4.949 | 2 | 50% | +2.208 |
| 0.10 | 30 | 2 | 0% | -3.594 | 2 | 50% | +2.866 |
| 0.10 | 60 | 2 | 0% | -3.594 | 2 | 50% | +2.866 |
| 0.10 | 120 | 2 | 0% | -3.594 | 2 | 50% | +2.866 |
| 0.15 | 30 | 0 | 0% | +0.000 | 2 | 50% | +3.373 |
| 0.15 | 60 | 0 | 0% | +0.000 | 2 | 50% | +3.373 |
| 0.15 | 120 | 0 | 0% | +0.000 | 2 | 50% | +3.373 |

## Scalp: best settings on first half, checked on second half

Train = first 2 windows, Test = last 2 windows.

| TP | SL | Candles | Min move % | Max px | Train trades | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|---|---|

**Rule:** trust a setting only if it is positive on BOTH halves with lots of trades. Few trades = luck.
