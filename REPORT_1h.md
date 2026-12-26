# BTC 1h paper trading report

Updated: 2026-12-26 01:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 395 | 51.6% | 51.3% | +1.11 | +0.003 | +3.26 / -3.47 | 6 |
| fair_03 | 428 | 43.0% | 45.5% | -124.98 | -0.292 | +4.68 / -4.04 | 15 |
| fair_10 | 368 | 41.6% | 44.0% | -105.14 | -0.286 | +4.36 / -3.59 | 12 |
| fair_fav | 401 | 61.3% | 63.2% | -93.07 | -0.232 | +3.42 / -6.03 | 8 |
| late_favorite | 210 | 86.7% | 86.4% | +1.52 | +0.007 | +1.30 / -8.39 | 2 |
| maker_fav | 281 | 83.3% | 85.0% | -49.70 | -0.177 | +1.48 / -8.41 | 3 |
| momentum | 269 | 56.5% | 61.4% | -144.18 | -0.536 | +3.75 / -6.11 | 7 |
| pct_scalp | 380 | 30.5% | n/a | -99.28 | -0.261 | +1.35 / -0.97 | 21 |
| scalp | 336 | 31.8% | n/a | -93.11 | -0.277 | +0.71 / -0.74 | 12 |
| ALL | 3075 | 51.5% | n/a | -688.86 | -0.224 | +2.81 / -3.44 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
