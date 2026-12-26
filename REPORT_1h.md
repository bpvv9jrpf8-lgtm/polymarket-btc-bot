# BTC 1h paper trading report

Updated: 2026-12-26 07:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 400 | 51.7% | 51.1% | +12.81 | +0.032 | +3.30 / -3.47 | 6 |
| fair_03 | 433 | 43.4% | 45.5% | -109.12 | -0.252 | +4.68 / -4.04 | 15 |
| fair_10 | 373 | 41.8% | 44.1% | -101.46 | -0.272 | +4.35 / -3.60 | 12 |
| fair_fav | 406 | 61.6% | 63.2% | -85.79 | -0.211 | +3.42 / -6.04 | 8 |
| late_favorite | 214 | 86.4% | 86.3% | -1.20 | -0.006 | +1.31 / -8.37 | 2 |
| maker_fav | 284 | 83.1% | 85.0% | -54.70 | -0.193 | +1.48 / -8.41 | 3 |
| momentum | 272 | 56.6% | 61.4% | -143.82 | -0.529 | +3.75 / -6.11 | 7 |
| pct_scalp | 384 | 30.5% | n/a | -100.75 | -0.262 | +1.35 / -0.97 | 21 |
| scalp | 339 | 32.2% | n/a | -92.79 | -0.274 | +0.71 / -0.74 | 12 |
| ALL | 3112 | 51.7% | n/a | -658.88 | -0.212 | +2.81 / -3.45 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
