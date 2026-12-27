# BTC 1h paper trading report

Updated: 2026-12-27 00:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 413 | 50.8% | 50.8% | -12.06 | -0.029 | +3.29 / -3.47 | 9 |
| fair_03 | 446 | 43.7% | 45.6% | -102.55 | -0.230 | +4.68 / -4.04 | 15 |
| fair_10 | 385 | 43.4% | 44.6% | -61.98 | -0.161 | +4.32 / -3.59 | 12 |
| fair_fav | 419 | 62.1% | 63.2% | -67.31 | -0.161 | +3.43 / -6.03 | 8 |
| late_favorite | 222 | 86.9% | 86.2% | +10.88 | +0.049 | +1.31 / -8.37 | 2 |
| maker_fav | 294 | 83.3% | 85.0% | -49.10 | -0.167 | +1.48 / -8.42 | 3 |
| momentum | 279 | 57.0% | 61.4% | -137.66 | -0.493 | +3.75 / -6.11 | 7 |
| pct_scalp | 397 | 30.7% | n/a | -102.72 | -0.259 | +1.35 / -0.97 | 21 |
| scalp | 350 | 32.3% | n/a | -93.93 | -0.268 | +0.72 / -0.74 | 12 |
| ALL | 3212 | 52.0% | n/a | -598.47 | -0.186 | +2.81 / -3.44 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
