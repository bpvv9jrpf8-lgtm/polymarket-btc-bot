# BTC 1h paper trading report

Updated: 2026-12-25 19:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 390 | 52.1% | 51.4% | +11.72 | +0.030 | +3.26 / -3.48 | 6 |
| fair_03 | 423 | 42.6% | 45.5% | -142.19 | -0.336 | +4.68 / -4.05 | 15 |
| fair_10 | 363 | 41.0% | 43.9% | -118.52 | -0.326 | +4.37 / -3.60 | 12 |
| fair_fav | 396 | 61.6% | 63.1% | -76.76 | -0.194 | +3.43 / -6.01 | 8 |
| late_favorite | 207 | 87.0% | 86.4% | +6.12 | +0.030 | +1.29 / -8.40 | 2 |
| maker_fav | 279 | 83.2% | 85.0% | -51.70 | -0.185 | +1.48 / -8.41 | 3 |
| momentum | 266 | 56.0% | 61.4% | -156.03 | -0.587 | +3.75 / -6.11 | 7 |
| pct_scalp | 375 | 29.9% | n/a | -103.56 | -0.276 | +1.36 / -0.97 | 21 |
| scalp | 331 | 32.0% | n/a | -90.95 | -0.275 | +0.72 / -0.74 | 12 |
| ALL | 3037 | 51.4% | n/a | -703.92 | -0.232 | +2.81 / -3.44 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
