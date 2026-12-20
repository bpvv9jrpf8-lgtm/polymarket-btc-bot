# BTC 5m paper trading report

Updated: 2026-12-20 19:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 3223 | 48.0% | 49.0% | -405.39 | -0.126 | +2.91 / -2.94 | 15 |
| fade | 147 | 27.9% | 20.6% | +101.54 | +0.691 | +7.82 / -2.07 | 10 |
| fair_03 | 3754 | 39.8% | 39.0% | +131.57 | +0.035 | +4.81 / -3.12 | 14 |
| fair_10 | 3315 | 37.6% | 35.2% | +677.72 | +0.204 | +5.36 / -2.91 | 15 |
| fair_fav | 2438 | 68.9% | 67.1% | +349.25 | +0.143 | +3.01 / -6.22 | 6 |
| late_favorite | 825 | 88.6% | 87.6% | +64.68 | +0.078 | +1.21 / -8.71 | 3 |
| maker_fav | 726 | 71.3% | 87.3% | -1157.20 | -1.594 | +1.24 / -8.65 | 5 |
| momentum | 716 | 60.6% | 59.6% | +34.56 | +0.048 | +3.88 / -5.84 | 8 |
| pct_scalp | 2006 | 45.8% | n/a | -423.82 | -0.211 | +1.97 / -2.06 | 11 |
| scalp | 294 | 54.1% | n/a | +6.19 | +0.021 | +1.61 / -1.84 | 9 |
| ALL | 17478 | 50.3% | n/a | -623.90 | -0.036 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
