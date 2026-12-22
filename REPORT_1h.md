# BTC 1h paper trading report

Updated: 2026-12-22 11:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 328 | 53.0% | 51.9% | +25.44 | +0.078 | +3.26 / -3.52 | 5 |
| fair_03 | 357 | 44.8% | 45.8% | -52.17 | -0.146 | +4.73 / -4.10 | 14 |
| fair_10 | 308 | 41.2% | 44.5% | -111.83 | -0.363 | +4.35 / -3.67 | 12 |
| fair_fav | 335 | 61.5% | 63.0% | -66.09 | -0.197 | +3.46 / -6.04 | 8 |
| late_favorite | 168 | 87.5% | 86.2% | +17.60 | +0.105 | +1.32 / -8.42 | 2 |
| maker_fav | 233 | 84.1% | 85.0% | -21.00 | -0.090 | +1.48 / -8.39 | 3 |
| momentum | 228 | 55.7% | 61.4% | -141.78 | -0.622 | +3.75 / -6.12 | 7 |
| pct_scalp | 319 | 28.8% | n/a | -93.71 | -0.294 | +1.35 / -0.96 | 21 |
| scalp | 279 | 31.2% | n/a | -79.65 | -0.285 | +0.73 / -0.74 | 12 |
| ALL | 2559 | 51.6% | n/a | -506.97 | -0.198 | +2.84 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
