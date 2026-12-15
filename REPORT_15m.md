# BTC 15m paper trading report

Updated: 2026-12-15 18:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 63.6% | 59.6% | +3.86 | +0.351 | +3.75 / -5.60 | 1 |
| control_random | 781 | 48.5% | 49.5% | -105.52 | -0.135 | +3.34 / -3.41 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 868 | 49.0% | 49.5% | -82.53 | -0.095 | +4.17 / -4.18 | 12 |
| fair_10 | 763 | 48.2% | 45.7% | +158.04 | +0.207 | +4.50 / -3.80 | 13 |
| fair_fav | 790 | 67.1% | 65.2% | +111.49 | +0.141 | +3.26 / -6.21 | 4 |
| late_favorite | 341 | 88.6% | 87.1% | +41.73 | +0.122 | +1.25 / -8.64 | 2 |
| maker_fav | 407 | 80.8% | 86.4% | -226.20 | -0.556 | +1.34 / -8.56 | 3 |
| momentum | 477 | 65.4% | 62.3% | +124.12 | +0.260 | +3.66 / -6.16 | 4 |
| pct_scalp | 734 | 39.6% | n/a | -129.17 | -0.176 | +1.56 / -1.32 | 11 |
| scalp | 325 | 41.2% | n/a | -89.54 | -0.276 | +0.94 / -1.13 | 15 |
| ALL | 5498 | 56.0% | n/a | -196.08 | -0.036 | +2.92 / -3.79 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
