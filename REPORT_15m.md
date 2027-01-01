# BTC 15m paper trading report

Updated: 2027-01-01 08:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 1945 | 49.6% | 49.6% | -74.23 | -0.038 | +3.33 / -3.35 | 12 |
| fade | 12 | 25.0% | 23.1% | +1.86 | +0.155 | +7.46 / -2.28 | 5 |
| fair_03 | 2134 | 50.6% | 49.3% | +175.41 | +0.082 | +4.20 / -4.13 | 12 |
| fair_10 | 1856 | 49.9% | 45.0% | +835.71 | +0.450 | +4.62 / -3.70 | 13 |
| fair_fav | 1958 | 68.1% | 64.7% | +578.97 | +0.296 | +3.30 / -6.13 | 5 |
| late_favorite | 885 | 86.3% | 87.0% | -79.67 | -0.090 | +1.26 / -8.65 | 3 |
| maker_fav | 1014 | 81.4% | 86.3% | -501.00 | -0.494 | +1.36 / -8.57 | 3 |
| momentum | 1092 | 66.3% | 62.3% | +389.36 | +0.357 | +3.69 / -6.19 | 4 |
| pct_scalp | 1790 | 37.8% | n/a | -395.03 | -0.221 | +1.55 / -1.30 | 14 |
| scalp | 737 | 45.3% | n/a | -73.27 | -0.099 | +1.07 / -1.07 | 15 |
| ALL | 13459 | 56.8% | n/a | +858.83 | +0.064 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
