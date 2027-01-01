# BTC 1h paper trading report

Updated: 2027-01-01 08:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 80.0% | 57.5% | +22.00 | +2.200 | +4.03 / -5.10 | 1 |
| control_random | 509 | 50.9% | 50.5% | -0.78 | -0.002 | +3.24 / -3.36 | 9 |
| fair_03 | 546 | 45.6% | 45.9% | -43.02 | -0.079 | +4.66 / -4.05 | 15 |
| fair_10 | 476 | 45.6% | 44.6% | +25.71 | +0.054 | +4.33 / -3.53 | 12 |
| fair_fav | 512 | 62.7% | 63.0% | -41.38 | -0.081 | +3.47 / -6.04 | 8 |
| late_favorite | 275 | 87.6% | 86.0% | +37.42 | +0.136 | +1.34 / -8.38 | 2 |
| maker_fav | 362 | 83.7% | 85.0% | -46.80 | -0.129 | +1.49 / -8.43 | 3 |
| momentum | 345 | 59.4% | 61.8% | -100.00 | -0.290 | +3.71 / -6.15 | 7 |
| pct_scalp | 488 | 28.9% | n/a | -150.16 | -0.308 | +1.35 / -0.98 | 25 |
| scalp | 432 | 33.3% | n/a | -107.00 | -0.248 | +0.73 / -0.74 | 12 |
| ALL | 3955 | 52.8% | n/a | -404.00 | -0.102 | +2.83 / -3.38 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
