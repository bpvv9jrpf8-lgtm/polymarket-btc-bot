# BTC 1h paper trading report

Updated: 2026-12-25 02:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 376 | 52.7% | 51.4% | +33.03 | +0.088 | +3.28 / -3.46 | 6 |
| fair_03 | 409 | 43.3% | 45.4% | -107.08 | -0.262 | +4.71 / -4.05 | 15 |
| fair_10 | 350 | 40.6% | 44.0% | -134.23 | -0.384 | +4.39 / -3.64 | 12 |
| fair_fav | 383 | 61.6% | 63.1% | -73.27 | -0.191 | +3.44 / -6.02 | 8 |
| late_favorite | 196 | 87.2% | 86.4% | +12.37 | +0.063 | +1.30 / -8.40 | 2 |
| maker_fav | 268 | 83.6% | 85.1% | -40.00 | -0.149 | +1.47 / -8.41 | 3 |
| momentum | 256 | 55.9% | 61.3% | -152.65 | -0.596 | +3.76 / -6.11 | 7 |
| pct_scalp | 363 | 30.3% | n/a | -94.90 | -0.261 | +1.36 / -0.97 | 21 |
| scalp | 319 | 32.9% | n/a | -83.69 | -0.262 | +0.72 / -0.74 | 12 |
| ALL | 2927 | 51.7% | n/a | -622.46 | -0.213 | +2.82 / -3.45 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
