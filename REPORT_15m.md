# BTC 15m paper trading report

Updated: 2026-12-20 13:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 20 | 55.0% | 58.8% | -8.49 | -0.425 | +3.94 / -5.76 | 3 |
| control_random | 1131 | 48.9% | 49.5% | -110.09 | -0.097 | +3.34 / -3.38 | 12 |
| fade | 3 | 0.0% | 22.7% | -6.91 | -2.303 | +0.00 / -2.30 | 3 |
| fair_03 | 1247 | 50.2% | 49.3% | +54.62 | +0.044 | +4.18 / -4.13 | 12 |
| fair_10 | 1081 | 49.0% | 45.2% | +368.97 | +0.341 | +4.59 / -3.75 | 13 |
| fair_fav | 1142 | 68.0% | 65.0% | +291.89 | +0.256 | +3.28 / -6.18 | 4 |
| late_favorite | 504 | 86.1% | 87.0% | -55.53 | -0.110 | +1.26 / -8.61 | 3 |
| maker_fav | 581 | 80.2% | 86.3% | -356.90 | -0.614 | +1.35 / -8.56 | 3 |
| momentum | 671 | 65.9% | 62.4% | +201.99 | +0.301 | +3.67 / -6.20 | 4 |
| pct_scalp | 1050 | 38.3% | n/a | -211.97 | -0.202 | +1.54 / -1.28 | 11 |
| scalp | 458 | 41.5% | n/a | -110.14 | -0.240 | +0.98 / -1.10 | 15 |
| ALL | 7888 | 56.2% | n/a | +57.43 | +0.007 | +2.95 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
