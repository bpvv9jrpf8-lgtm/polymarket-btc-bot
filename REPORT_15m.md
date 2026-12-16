# BTC 15m paper trading report

Updated: 2026-12-16 23:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 12 | 58.3% | 59.8% | -2.29 | -0.191 | +3.75 / -5.71 | 2 |
| control_random | 878 | 48.7% | 49.8% | -125.30 | -0.143 | +3.29 / -3.40 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 976 | 50.0% | 49.4% | +13.08 | +0.013 | +4.17 / -4.15 | 12 |
| fair_10 | 854 | 48.2% | 45.2% | +219.51 | +0.257 | +4.55 / -3.74 | 13 |
| fair_fav | 893 | 68.2% | 65.1% | +231.99 | +0.260 | +3.27 / -6.20 | 4 |
| late_favorite | 380 | 87.6% | 87.1% | +11.03 | +0.029 | +1.25 / -8.64 | 2 |
| maker_fav | 457 | 81.0% | 86.4% | -249.10 | -0.545 | +1.34 / -8.56 | 3 |
| momentum | 538 | 66.4% | 62.4% | +189.18 | +0.352 | +3.66 / -6.17 | 4 |
| pct_scalp | 825 | 39.8% | n/a | -137.21 | -0.166 | +1.56 / -1.30 | 11 |
| scalp | 366 | 41.8% | n/a | -97.36 | -0.266 | +0.96 / -1.15 | 15 |
| ALL | 6180 | 56.4% | n/a | +51.17 | +0.008 | +2.93 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
