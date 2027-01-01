# BTC 1h paper trading report

Updated: 2027-01-01 02:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 77.8% | 58.2% | +17.15 | +1.906 | +3.91 / -5.10 | 1 |
| control_random | 504 | 50.8% | 50.4% | +3.51 | +0.007 | +3.25 / -3.34 | 9 |
| fair_03 | 541 | 45.5% | 45.9% | -46.07 | -0.085 | +4.66 / -4.04 | 15 |
| fair_10 | 471 | 45.4% | 44.5% | +23.37 | +0.050 | +4.34 / -3.52 | 12 |
| fair_fav | 507 | 62.7% | 63.1% | -40.34 | -0.080 | +3.46 / -6.04 | 8 |
| late_favorite | 272 | 87.5% | 86.0% | +33.98 | +0.125 | +1.34 / -8.38 | 2 |
| maker_fav | 360 | 83.6% | 85.0% | -49.60 | -0.138 | +1.49 / -8.43 | 3 |
| momentum | 342 | 59.6% | 61.8% | -90.16 | -0.264 | +3.71 / -6.14 | 7 |
| pct_scalp | 483 | 28.8% | n/a | -150.28 | -0.311 | +1.35 / -0.98 | 25 |
| scalp | 428 | 33.4% | n/a | -105.80 | -0.247 | +0.73 / -0.74 | 12 |
| ALL | 3917 | 52.7% | n/a | -404.24 | -0.103 | +2.83 / -3.38 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
