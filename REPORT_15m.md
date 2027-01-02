# BTC 15m paper trading report

Updated: 2027-01-02 07:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 2020 | 49.8% | 49.8% | -70.48 | -0.035 | +3.32 / -3.36 | 12 |
| fade | 12 | 25.0% | 23.1% | +1.86 | +0.155 | +7.46 / -2.28 | 5 |
| fair_03 | 2218 | 50.8% | 49.3% | +246.47 | +0.111 | +4.21 / -4.12 | 12 |
| fair_10 | 1931 | 50.2% | 44.8% | +950.61 | +0.492 | +4.64 / -3.68 | 13 |
| fair_fav | 2033 | 68.2% | 64.7% | +619.21 | +0.305 | +3.31 / -6.13 | 5 |
| late_favorite | 920 | 86.4% | 87.0% | -74.39 | -0.081 | +1.27 / -8.65 | 3 |
| maker_fav | 1050 | 81.2% | 86.3% | -533.20 | -0.508 | +1.36 / -8.58 | 3 |
| momentum | 1122 | 66.3% | 62.3% | +401.32 | +0.358 | +3.69 / -6.20 | 4 |
| pct_scalp | 1862 | 38.1% | n/a | -395.57 | -0.212 | +1.56 / -1.30 | 14 |
| scalp | 763 | 45.0% | n/a | -83.82 | -0.110 | +1.07 / -1.07 | 15 |
| ALL | 13967 | 57.0% | n/a | +1062.70 | +0.076 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
