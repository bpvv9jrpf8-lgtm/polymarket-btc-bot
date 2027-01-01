# BTC 15m paper trading report

Updated: 2027-01-01 02:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 1924 | 49.5% | 49.7% | -94.53 | -0.049 | +3.33 / -3.36 | 12 |
| fade | 12 | 25.0% | 23.1% | +1.86 | +0.155 | +7.46 / -2.28 | 5 |
| fair_03 | 2112 | 50.5% | 49.2% | +178.70 | +0.085 | +4.21 / -4.12 | 12 |
| fair_10 | 1836 | 49.8% | 44.9% | +834.61 | +0.455 | +4.63 / -3.70 | 13 |
| fair_fav | 1936 | 68.0% | 64.7% | +556.84 | +0.288 | +3.30 / -6.13 | 5 |
| late_favorite | 877 | 86.5% | 87.0% | -60.08 | -0.069 | +1.26 / -8.64 | 3 |
| maker_fav | 1002 | 81.4% | 86.3% | -488.50 | -0.488 | +1.36 / -8.58 | 3 |
| momentum | 1081 | 66.1% | 62.2% | +373.86 | +0.346 | +3.69 / -6.19 | 4 |
| pct_scalp | 1771 | 37.7% | n/a | -398.42 | -0.225 | +1.55 / -1.30 | 14 |
| scalp | 731 | 45.6% | n/a | -68.10 | -0.093 | +1.07 / -1.07 | 15 |
| ALL | 13318 | 56.8% | n/a | +836.95 | +0.063 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
