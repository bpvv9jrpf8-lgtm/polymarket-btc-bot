# BTC 1h paper trading report

Updated: 2026-12-22 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 336 | 53.0% | 51.6% | +32.33 | +0.096 | +3.30 / -3.51 | 5 |
| fair_03 | 366 | 44.5% | 45.7% | -60.04 | -0.164 | +4.73 / -4.09 | 14 |
| fair_10 | 315 | 41.3% | 44.4% | -112.31 | -0.357 | +4.37 / -3.68 | 12 |
| fair_fav | 343 | 61.5% | 63.0% | -68.05 | -0.198 | +3.46 / -6.05 | 8 |
| late_favorite | 172 | 87.8% | 86.2% | +22.81 | +0.133 | +1.32 / -8.42 | 2 |
| maker_fav | 239 | 84.1% | 85.0% | -22.20 | -0.093 | +1.48 / -8.41 | 3 |
| momentum | 232 | 55.6% | 61.4% | -146.88 | -0.633 | +3.75 / -6.13 | 7 |
| pct_scalp | 327 | 29.4% | n/a | -92.33 | -0.282 | +1.35 / -0.96 | 21 |
| scalp | 285 | 31.2% | n/a | -82.32 | -0.289 | +0.72 / -0.75 | 12 |
| ALL | 2619 | 51.6% | n/a | -512.79 | -0.196 | +2.85 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
