# Backtest on recorded data

Windows with full data: **0** (~0.0 hours of trading). Size 10 contracts per trade. Fees included.

| Strategy | Trades | Win % | P&L ($) | $ per trade | Avg win / avg loss |
|---|---|---|---|---|---|
| momentum | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |
| late_favorite | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |
| fade | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |
| scalp (default settings) | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |
| fair_value (default) | 0 | 0% | +0.00 | +0.000 | +0.00 / +0.00 |

## Fair value: required edge, first half vs second half

| Edge | Start s | Train trades | Train win % | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|
| 0.00 | 30 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.00 | 60 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.00 | 120 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.03 | 30 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.03 | 60 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.03 | 120 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.06 | 30 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.06 | 60 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.06 | 120 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.10 | 30 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.10 | 60 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.10 | 120 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.15 | 30 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.15 | 60 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |
| 0.15 | 120 | 0 | 0% | +0.000 | 0 | 0% | +0.000 |

## Scalp: best settings on first half, checked on second half

Train = first 0 windows, Test = last 0 windows.

| TP | SL | Candles | Min move % | Max px | Train trades | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|---|---|

**Rule:** trust a setting only if it is positive on BOTH halves with lots of trades. Few trades = luck.
