# BTC 15m paper trading report

Updated: 2026-12-13 01:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 625 | 48.8% | 50.1% | -105.10 | -0.168 | +3.28 / -3.46 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 695 | 49.1% | 49.4% | -50.90 | -0.073 | +4.19 / -4.18 | 12 |
| fair_10 | 610 | 48.9% | 45.6% | +170.26 | +0.279 | +4.53 / -3.78 | 12 |
| fair_fav | 634 | 68.1% | 65.4% | +147.08 | +0.232 | +3.26 / -6.24 | 4 |
| late_favorite | 274 | 88.7% | 87.3% | +31.26 | +0.114 | +1.23 / -8.62 | 2 |
| maker_fav | 312 | 80.4% | 86.2% | -180.40 | -0.578 | +1.35 / -8.53 | 2 |
| momentum | 398 | 66.6% | 62.1% | +157.79 | +0.396 | +3.67 / -6.13 | 4 |
| pct_scalp | 587 | 39.5% | n/a | -106.22 | -0.181 | +1.58 / -1.33 | 11 |
| scalp | 263 | 39.5% | n/a | -81.53 | -0.310 | +0.95 / -1.14 | 15 |
| ALL | 4409 | 56.2% | n/a | -11.98 | -0.003 | +2.94 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
