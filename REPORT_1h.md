# BTC 1h paper trading report

Updated: 2026-12-24 03:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 6 | 100.0% | 60.3% | +23.51 | +3.918 | +3.92 / +0.00 | 0 |
| control_random | 358 | 53.4% | 51.8% | +41.19 | +0.115 | +3.29 / -3.51 | 6 |
| fair_03 | 390 | 44.6% | 45.7% | -61.22 | -0.157 | +4.70 / -4.07 | 14 |
| fair_10 | 335 | 40.9% | 44.2% | -124.61 | -0.372 | +4.38 / -3.66 | 12 |
| fair_fav | 366 | 61.7% | 63.2% | -69.95 | -0.191 | +3.43 / -6.04 | 8 |
| late_favorite | 186 | 87.6% | 86.3% | +19.89 | +0.107 | +1.31 / -8.38 | 2 |
| maker_fav | 257 | 84.0% | 85.1% | -26.10 | -0.102 | +1.48 / -8.42 | 3 |
| momentum | 244 | 55.7% | 61.4% | -150.36 | -0.616 | +3.74 / -6.10 | 7 |
| pct_scalp | 348 | 30.2% | n/a | -91.86 | -0.264 | +1.36 / -0.96 | 21 |
| scalp | 304 | 32.6% | n/a | -80.55 | -0.265 | +0.72 / -0.74 | 12 |
| ALL | 2794 | 52.0% | n/a | -520.06 | -0.186 | +2.82 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
