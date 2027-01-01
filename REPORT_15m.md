# BTC 15m paper trading report

Updated: 2027-01-01 13:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 1962 | 49.7% | 49.7% | -78.16 | -0.040 | +3.32 / -3.36 | 12 |
| fade | 12 | 25.0% | 23.1% | +1.86 | +0.155 | +7.46 / -2.28 | 5 |
| fair_03 | 2155 | 50.6% | 49.3% | +187.13 | +0.087 | +4.19 / -4.12 | 12 |
| fair_10 | 1875 | 50.0% | 45.0% | +859.51 | +0.458 | +4.62 / -3.70 | 13 |
| fair_fav | 1976 | 68.1% | 64.7% | +568.09 | +0.287 | +3.30 / -6.14 | 5 |
| late_favorite | 892 | 86.3% | 87.0% | -80.63 | -0.090 | +1.27 / -8.65 | 3 |
| maker_fav | 1020 | 81.4% | 86.3% | -504.10 | -0.494 | +1.36 / -8.58 | 3 |
| momentum | 1094 | 66.4% | 62.3% | +396.46 | +0.362 | +3.69 / -6.19 | 4 |
| pct_scalp | 1806 | 38.1% | n/a | -383.53 | -0.212 | +1.56 / -1.30 | 14 |
| scalp | 740 | 45.3% | n/a | -73.45 | -0.099 | +1.07 / -1.07 | 15 |
| ALL | 13568 | 56.9% | n/a | +893.88 | +0.066 | +2.96 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
