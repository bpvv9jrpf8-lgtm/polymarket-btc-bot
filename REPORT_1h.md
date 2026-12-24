# BTC 1h paper trading report

Updated: 2026-12-24 15:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 367 | 52.9% | 51.6% | +32.56 | +0.089 | +3.29 / -3.50 | 6 |
| fair_03 | 400 | 44.0% | 45.7% | -87.30 | -0.218 | +4.70 / -4.09 | 14 |
| fair_10 | 343 | 40.8% | 44.3% | -132.90 | -0.387 | +4.38 / -3.68 | 12 |
| fair_fav | 376 | 61.7% | 63.1% | -69.54 | -0.185 | +3.44 / -6.03 | 8 |
| late_favorite | 192 | 87.5% | 86.4% | +16.57 | +0.086 | +1.30 / -8.40 | 2 |
| maker_fav | 263 | 83.7% | 85.1% | -37.70 | -0.143 | +1.47 / -8.41 | 3 |
| momentum | 251 | 55.8% | 61.4% | -152.21 | -0.606 | +3.76 / -6.11 | 7 |
| pct_scalp | 357 | 30.3% | n/a | -92.84 | -0.260 | +1.35 / -0.96 | 21 |
| scalp | 313 | 32.9% | n/a | -82.60 | -0.264 | +0.72 / -0.75 | 12 |
| ALL | 2869 | 51.8% | n/a | -588.01 | -0.205 | +2.82 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
