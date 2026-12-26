# BTC 1h paper trading report

Updated: 2026-12-26 18:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 409 | 50.9% | 50.7% | -7.31 | -0.018 | +3.30 / -3.45 | 9 |
| fair_03 | 442 | 43.4% | 45.5% | -111.07 | -0.251 | +4.69 / -4.05 | 15 |
| fair_10 | 381 | 42.8% | 44.5% | -79.82 | -0.210 | +4.31 / -3.59 | 12 |
| fair_fav | 415 | 61.7% | 63.2% | -82.12 | -0.198 | +3.43 / -6.03 | 8 |
| late_favorite | 220 | 86.8% | 86.2% | +8.53 | +0.039 | +1.32 / -8.37 | 2 |
| maker_fav | 291 | 83.5% | 85.0% | -43.90 | -0.151 | +1.48 / -8.41 | 3 |
| momentum | 277 | 57.0% | 61.5% | -135.66 | -0.490 | +3.75 / -6.12 | 7 |
| pct_scalp | 393 | 30.5% | n/a | -102.95 | -0.262 | +1.35 / -0.97 | 21 |
| scalp | 347 | 32.6% | n/a | -92.35 | -0.266 | +0.72 / -0.74 | 12 |
| ALL | 3182 | 51.9% | n/a | -628.70 | -0.198 | +2.81 / -3.44 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
