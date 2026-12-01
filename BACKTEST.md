# Backtest on recorded data

Windows with full data: **64** (~5.3 hours of trading). Size 10 contracts per trade. Fees included.

| Strategy | Trades | Win % | P&L ($) | $ per trade | Avg win / avg loss |
|---|---|---|---|---|---|
| momentum | 6 | 83% | +14.30 | +2.384 | +3.81 / -4.75 |
| late_favorite | 14 | 100% | +17.09 | +1.220 | +1.22 / +0.00 |
| fade | 2 | 0% | -4.88 | -2.438 | +0.00 / -2.44 |
| scalp (default settings) | 2 | 100% | +3.06 | +1.530 | +1.53 / +0.00 |

## Scalp: best settings on first half, checked on second half

Train = first 32 windows, Test = last 32 windows.

| TP | SL | Candles | Min move % | Max px | Train trades | Train $/trade | Test trades | Test win % | Test $/trade |
|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.15 | 1 | 0.02 | 0.85 | 16 | +0.161 | 14 | 64% | -0.059 |
| 0.12 | 0.05 | 1 | 0.04 | 0.7 | 8 | +0.088 | 5 | 40% | -0.539 |
| 0.12 | 0.08 | 1 | 0.04 | 0.7 | 8 | +0.088 | 5 | 40% | -1.091 |
| 0.12 | 0.15 | 2 | 0.0 | 0.85 | 10 | +0.080 | 9 | 56% | -0.246 |
| 0.08 | 0.15 | 1 | 0.02 | 0.85 | 16 | +0.047 | 14 | 64% | -0.160 |
| 0.04 | 0.15 | 2 | 0.0 | 0.85 | 10 | +0.029 | 9 | 56% | -0.505 |
| 0.06 | 0.15 | 2 | 0.0 | 0.85 | 10 | +0.029 | 9 | 56% | -0.483 |
| 0.08 | 0.15 | 2 | 0.0 | 0.85 | 10 | +0.029 | 9 | 56% | -0.438 |

**Rule:** trust a setting only if it is positive on BOTH halves with lots of trades. Few trades = luck.
