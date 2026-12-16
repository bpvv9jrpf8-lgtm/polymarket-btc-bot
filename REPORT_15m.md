# BTC 15m paper trading report

Updated: 2026-12-16 17:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 12 | 58.3% | 59.8% | -2.29 | -0.191 | +3.75 / -5.71 | 2 |
| control_random | 856 | 48.8% | 49.9% | -122.96 | -0.144 | +3.28 / -3.41 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 955 | 49.5% | 49.4% | -25.93 | -0.027 | +4.17 / -4.14 | 12 |
| fair_10 | 835 | 48.4% | 45.2% | +230.07 | +0.276 | +4.55 / -3.73 | 13 |
| fair_fav | 872 | 67.9% | 65.2% | +195.88 | +0.225 | +3.26 / -6.20 | 4 |
| late_favorite | 373 | 87.9% | 87.2% | +19.93 | +0.053 | +1.25 / -8.65 | 2 |
| maker_fav | 447 | 81.2% | 86.4% | -233.70 | -0.523 | +1.34 / -8.56 | 3 |
| momentum | 523 | 66.9% | 62.4% | +213.60 | +0.408 | +3.66 / -6.17 | 4 |
| pct_scalp | 805 | 39.9% | n/a | -135.02 | -0.168 | +1.56 / -1.31 | 11 |
| scalp | 356 | 41.3% | n/a | -98.89 | -0.278 | +0.95 / -1.14 | 15 |
| ALL | 6035 | 56.4% | n/a | +38.36 | +0.006 | +2.92 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
