# BTC 1h paper trading report

Updated: 2026-12-28 11:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 436 | 50.9% | 50.4% | +6.29 | +0.014 | +3.32 / -3.41 | 9 |
| fair_03 | 470 | 44.3% | 45.6% | -85.73 | -0.182 | +4.71 / -4.07 | 15 |
| fair_10 | 408 | 44.6% | 44.7% | -22.43 | -0.055 | +4.33 / -3.59 | 12 |
| fair_fav | 441 | 61.7% | 63.1% | -83.26 | -0.189 | +3.45 / -6.05 | 8 |
| late_favorite | 233 | 87.1% | 86.1% | +17.39 | +0.075 | +1.32 / -8.36 | 2 |
| maker_fav | 313 | 84.0% | 85.0% | -29.90 | -0.096 | +1.49 / -8.41 | 3 |
| momentum | 297 | 57.9% | 61.6% | -123.92 | -0.417 | +3.74 / -6.13 | 7 |
| pct_scalp | 418 | 29.4% | n/a | -121.60 | -0.291 | +1.35 / -0.97 | 21 |
| scalp | 367 | 32.7% | n/a | -95.29 | -0.260 | +0.72 / -0.74 | 12 |
| ALL | 3391 | 52.3% | n/a | -516.64 | -0.152 | +2.84 / -3.42 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
