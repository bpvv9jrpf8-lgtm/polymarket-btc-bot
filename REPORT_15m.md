# BTC 15m paper trading report

Updated: 2027-01-02 01:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 2000 | 49.8% | 49.8% | -76.87 | -0.038 | +3.31 / -3.36 | 12 |
| fade | 12 | 25.0% | 23.1% | +1.86 | +0.155 | +7.46 / -2.28 | 5 |
| fair_03 | 2196 | 50.6% | 49.3% | +193.67 | +0.088 | +4.20 / -4.12 | 12 |
| fair_10 | 1911 | 50.0% | 44.9% | +897.75 | +0.470 | +4.63 / -3.69 | 13 |
| fair_fav | 2012 | 68.1% | 64.7% | +591.89 | +0.294 | +3.31 / -6.13 | 5 |
| late_favorite | 907 | 86.4% | 87.0% | -72.66 | -0.080 | +1.26 / -8.65 | 3 |
| maker_fav | 1039 | 81.2% | 86.3% | -529.40 | -0.510 | +1.35 / -8.58 | 3 |
| momentum | 1112 | 66.3% | 62.3% | +393.60 | +0.354 | +3.68 / -6.19 | 4 |
| pct_scalp | 1843 | 38.3% | n/a | -382.42 | -0.207 | +1.56 / -1.30 | 14 |
| scalp | 754 | 44.8% | n/a | -85.60 | -0.114 | +1.07 / -1.07 | 15 |
| ALL | 13822 | 56.9% | n/a | +932.52 | +0.067 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
