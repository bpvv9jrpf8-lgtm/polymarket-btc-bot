# BTC 1h paper trading report

Updated: 2027-01-01 13:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 81.8% | 57.2% | +26.55 | +2.414 | +4.08 / -5.10 | 1 |
| control_random | 512 | 51.0% | 50.5% | +5.12 | +0.010 | +3.24 / -3.35 | 9 |
| fair_03 | 550 | 45.8% | 45.9% | -27.59 | -0.050 | +4.67 / -4.04 | 15 |
| fair_10 | 478 | 45.6% | 44.7% | +25.63 | +0.054 | +4.32 / -3.53 | 12 |
| fair_fav | 516 | 62.8% | 63.0% | -35.87 | -0.070 | +3.47 / -6.04 | 8 |
| late_favorite | 277 | 87.7% | 86.0% | +40.96 | +0.148 | +1.34 / -8.38 | 2 |
| maker_fav | 364 | 83.8% | 85.0% | -43.40 | -0.119 | +1.49 / -8.43 | 3 |
| momentum | 347 | 59.7% | 61.9% | -93.10 | -0.268 | +3.71 / -6.15 | 7 |
| pct_scalp | 491 | 28.9% | n/a | -151.05 | -0.308 | +1.35 / -0.98 | 25 |
| scalp | 435 | 33.8% | n/a | -104.70 | -0.241 | +0.73 / -0.74 | 12 |
| ALL | 3981 | 53.0% | n/a | -357.44 | -0.090 | +2.83 / -3.38 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
