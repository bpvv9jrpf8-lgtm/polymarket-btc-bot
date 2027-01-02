# BTC 15m paper trading report

Updated: 2027-01-02 13:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 2040 | 49.8% | 49.9% | -90.70 | -0.044 | +3.31 / -3.37 | 12 |
| fade | 13 | 23.1% | 23.3% | -0.78 | -0.060 | +7.46 / -2.32 | 5 |
| fair_03 | 2240 | 50.8% | 49.3% | +247.30 | +0.110 | +4.21 / -4.12 | 12 |
| fair_10 | 1949 | 50.1% | 44.8% | +950.36 | +0.488 | +4.64 / -3.68 | 13 |
| fair_fav | 2051 | 68.2% | 64.7% | +624.07 | +0.304 | +3.31 / -6.13 | 5 |
| late_favorite | 926 | 86.4% | 87.0% | -76.93 | -0.083 | +1.27 / -8.65 | 3 |
| maker_fav | 1059 | 81.2% | 86.3% | -541.10 | -0.511 | +1.36 / -8.58 | 3 |
| momentum | 1133 | 66.2% | 62.3% | +387.90 | +0.342 | +3.68 / -6.20 | 4 |
| pct_scalp | 1881 | 38.2% | n/a | -395.51 | -0.210 | +1.55 / -1.30 | 14 |
| scalp | 769 | 44.9% | n/a | -84.52 | -0.110 | +1.07 / -1.07 | 15 |
| ALL | 14097 | 56.9% | n/a | +1020.81 | +0.072 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
