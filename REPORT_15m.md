# BTC 15m paper trading report

Updated: 2026-12-24 03:31 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 61.5% | 58.8% | +5.91 | +0.227 | +4.01 / -5.82 | 3 |
| control_random | 1371 | 49.1% | 49.1% | -50.16 | -0.037 | +3.38 / -3.33 | 12 |
| fade | 5 | 0.0% | 22.6% | -11.48 | -2.296 | +0.00 / -2.30 | 5 |
| fair_03 | 1510 | 49.7% | 49.4% | -18.10 | -0.012 | +4.19 / -4.16 | 12 |
| fair_10 | 1309 | 48.4% | 45.0% | +394.12 | +0.301 | +4.61 / -3.75 | 13 |
| fair_fav | 1381 | 68.1% | 65.0% | +360.13 | +0.261 | +3.28 / -6.17 | 4 |
| late_favorite | 621 | 85.7% | 87.0% | -96.83 | -0.156 | +1.26 / -8.64 | 3 |
| maker_fav | 713 | 80.4% | 86.4% | -427.00 | -0.599 | +1.35 / -8.57 | 3 |
| momentum | 810 | 66.0% | 62.3% | +265.99 | +0.328 | +3.67 / -6.18 | 4 |
| pct_scalp | 1275 | 38.6% | n/a | -239.84 | -0.188 | +1.55 / -1.28 | 11 |
| scalp | 549 | 42.3% | n/a | -110.49 | -0.201 | +1.01 / -1.09 | 15 |
| ALL | 9570 | 56.2% | n/a | +72.25 | +0.008 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
