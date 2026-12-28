# BTC 1h paper trading report

Updated: 2026-12-28 17:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 441 | 51.0% | 50.6% | +3.24 | +0.007 | +3.29 / -3.41 | 9 |
| fair_03 | 475 | 44.2% | 45.7% | -91.39 | -0.192 | +4.71 / -4.08 | 15 |
| fair_10 | 413 | 45.0% | 44.9% | -11.08 | -0.027 | +4.33 / -3.59 | 12 |
| fair_fav | 446 | 61.7% | 63.0% | -81.41 | -0.183 | +3.46 / -6.04 | 8 |
| late_favorite | 235 | 87.2% | 86.1% | +20.34 | +0.087 | +1.32 / -8.36 | 2 |
| maker_fav | 316 | 83.9% | 85.0% | -35.40 | -0.112 | +1.49 / -8.42 | 3 |
| momentum | 300 | 58.3% | 61.6% | -111.87 | -0.373 | +3.74 / -6.13 | 7 |
| pct_scalp | 423 | 29.1% | n/a | -126.51 | -0.299 | +1.35 / -0.97 | 23 |
| scalp | 371 | 32.6% | n/a | -97.40 | -0.263 | +0.72 / -0.74 | 12 |
| ALL | 3428 | 52.3% | n/a | -509.68 | -0.149 | +2.84 / -3.42 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
