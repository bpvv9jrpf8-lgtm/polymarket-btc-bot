# BTC 15m paper trading report

Updated: 2026-12-18 03:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 17 | 58.8% | 58.7% | -0.64 | -0.038 | +3.94 / -5.72 | 2 |
| control_random | 966 | 48.8% | 49.5% | -106.19 | -0.110 | +3.34 / -3.39 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1077 | 50.0% | 49.2% | +39.98 | +0.037 | +4.19 / -4.12 | 12 |
| fair_10 | 934 | 47.8% | 44.8% | +231.99 | +0.248 | +4.59 / -3.72 | 13 |
| fair_fav | 981 | 68.2% | 65.0% | +269.48 | +0.275 | +3.29 / -6.18 | 4 |
| late_favorite | 416 | 87.0% | 87.0% | -9.66 | -0.023 | +1.26 / -8.62 | 3 |
| maker_fav | 498 | 80.7% | 86.4% | -283.40 | -0.569 | +1.34 / -8.56 | 3 |
| momentum | 587 | 65.6% | 62.4% | +157.83 | +0.269 | +3.66 / -6.19 | 4 |
| pct_scalp | 906 | 39.6% | n/a | -151.77 | -0.168 | +1.55 / -1.30 | 11 |
| scalp | 402 | 41.8% | n/a | -104.14 | -0.259 | +0.96 / -1.13 | 15 |
| ALL | 6786 | 56.2% | n/a | +39.22 | +0.006 | +2.95 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
