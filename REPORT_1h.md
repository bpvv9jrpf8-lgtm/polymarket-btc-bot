# BTC 1h paper trading report

Updated: 2026-12-20 07:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 289 | 52.6% | 51.7% | +15.74 | +0.054 | +3.31 / -3.56 | 5 |
| fair_03 | 314 | 45.2% | 46.0% | -39.10 | -0.125 | +4.70 / -4.11 | 14 |
| fair_10 | 273 | 39.6% | 44.6% | -148.17 | -0.543 | +4.31 / -3.72 | 12 |
| fair_fav | 295 | 63.1% | 63.1% | -16.42 | -0.056 | +3.46 / -6.05 | 8 |
| late_favorite | 152 | 86.8% | 86.1% | +7.67 | +0.050 | +1.34 / -8.43 | 2 |
| maker_fav | 208 | 83.7% | 85.1% | -30.20 | -0.145 | +1.47 / -8.40 | 3 |
| momentum | 200 | 56.0% | 61.3% | -116.03 | -0.580 | +3.75 / -6.10 | 6 |
| pct_scalp | 280 | 28.2% | n/a | -88.39 | -0.316 | +1.35 / -0.97 | 21 |
| scalp | 244 | 31.6% | n/a | -69.08 | -0.283 | +0.73 / -0.75 | 12 |
| ALL | 2257 | 51.6% | n/a | -476.68 | -0.211 | +2.84 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
