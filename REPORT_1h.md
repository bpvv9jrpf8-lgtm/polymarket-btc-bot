# BTC 1h paper trading report

Updated: 2026-12-27 23:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 432 | 50.7% | 50.5% | -7.16 | -0.017 | +3.29 / -3.42 | 9 |
| fair_03 | 465 | 44.3% | 45.6% | -82.51 | -0.177 | +4.71 / -4.07 | 15 |
| fair_10 | 403 | 44.4% | 44.7% | -27.74 | -0.069 | +4.34 / -3.59 | 12 |
| fair_fav | 437 | 62.0% | 63.2% | -70.85 | -0.162 | +3.45 / -6.06 | 8 |
| late_favorite | 232 | 87.5% | 86.2% | +25.42 | +0.110 | +1.32 / -8.37 | 2 |
| maker_fav | 308 | 84.1% | 85.0% | -27.70 | -0.090 | +1.49 / -8.42 | 3 |
| momentum | 294 | 57.5% | 61.6% | -135.27 | -0.460 | +3.74 / -6.13 | 7 |
| pct_scalp | 414 | 29.7% | n/a | -117.59 | -0.284 | +1.35 / -0.97 | 21 |
| scalp | 363 | 32.5% | n/a | -95.88 | -0.264 | +0.72 / -0.74 | 12 |
| ALL | 3356 | 52.3% | n/a | -517.47 | -0.154 | +2.83 / -3.42 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
