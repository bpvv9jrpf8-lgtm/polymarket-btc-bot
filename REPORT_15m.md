# BTC 15m paper trading report

Updated: 2027-01-01 19:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 1981 | 49.8% | 49.8% | -73.28 | -0.037 | +3.31 / -3.36 | 12 |
| fade | 12 | 25.0% | 23.1% | +1.86 | +0.155 | +7.46 / -2.28 | 5 |
| fair_03 | 2176 | 50.6% | 49.3% | +197.26 | +0.091 | +4.20 / -4.13 | 12 |
| fair_10 | 1893 | 50.0% | 44.9% | +868.59 | +0.459 | +4.62 / -3.70 | 13 |
| fair_fav | 1994 | 68.1% | 64.7% | +585.23 | +0.293 | +3.30 / -6.13 | 5 |
| late_favorite | 901 | 86.5% | 87.0% | -70.42 | -0.078 | +1.26 / -8.65 | 3 |
| maker_fav | 1026 | 81.3% | 86.3% | -515.10 | -0.502 | +1.36 / -8.58 | 3 |
| momentum | 1102 | 66.2% | 62.3% | +386.58 | +0.351 | +3.68 / -6.19 | 4 |
| pct_scalp | 1826 | 38.3% | n/a | -378.10 | -0.207 | +1.56 / -1.30 | 14 |
| scalp | 745 | 45.1% | n/a | -77.95 | -0.105 | +1.07 / -1.07 | 15 |
| ALL | 13692 | 56.9% | n/a | +925.37 | +0.068 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
