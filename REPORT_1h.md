# BTC 1h paper trading report

Updated: 2026-12-07 14:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 71 | 52.1% | 55.1% | -23.73 | -0.334 | +3.18 / -4.16 | 4 |
| fair_03 | 77 | 42.9% | 42.4% | +0.20 | +0.003 | +5.09 / -3.81 | 7 |
| fair_10 | 68 | 33.8% | 42.3% | -60.38 | -0.888 | +4.23 / -3.50 | 7 |
| fair_fav | 73 | 69.9% | 63.0% | +46.63 | +0.639 | +3.57 / -6.16 | 3 |
| late_favorite | 34 | 85.3% | 86.3% | -4.32 | -0.127 | +1.31 / -8.47 | 2 |
| maker_fav | 49 | 81.6% | 85.3% | -17.80 | -0.363 | +1.46 / -8.46 | 2 |
| momentum | 46 | 63.0% | 61.2% | +6.26 | +0.136 | +3.77 / -6.06 | 2 |
| pct_scalp | 73 | 28.8% | n/a | -20.22 | -0.277 | +1.42 / -0.96 | 9 |
| scalp | 66 | 24.2% | n/a | -26.85 | -0.407 | +0.83 / -0.80 | 10 |
| ALL | 557 | 50.1% | n/a | -100.20 | -0.180 | +2.92 / -3.29 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
