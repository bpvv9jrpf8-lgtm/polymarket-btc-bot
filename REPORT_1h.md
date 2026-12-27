# BTC 1h paper trading report

Updated: 2026-12-27 12:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 423 | 50.6% | 50.8% | -23.23 | -0.055 | +3.28 / -3.47 | 9 |
| fair_03 | 456 | 44.3% | 45.5% | -73.62 | -0.161 | +4.70 / -4.03 | 15 |
| fair_10 | 394 | 44.2% | 44.7% | -37.17 | -0.094 | +4.32 / -3.59 | 12 |
| fair_fav | 428 | 62.4% | 63.1% | -49.86 | -0.116 | +3.45 / -6.04 | 8 |
| late_favorite | 228 | 87.3% | 86.2% | +19.53 | +0.086 | +1.32 / -8.37 | 2 |
| maker_fav | 302 | 83.8% | 85.0% | -37.20 | -0.123 | +1.48 / -8.42 | 3 |
| momentum | 286 | 57.0% | 61.5% | -143.49 | -0.502 | +3.75 / -6.13 | 7 |
| pct_scalp | 406 | 30.3% | n/a | -109.40 | -0.269 | +1.35 / -0.97 | 21 |
| scalp | 356 | 32.3% | n/a | -94.92 | -0.267 | +0.72 / -0.74 | 12 |
| ALL | 3286 | 52.2% | n/a | -531.41 | -0.162 | +2.82 / -3.43 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
