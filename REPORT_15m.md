# BTC 15m paper trading report

Updated: 2026-12-12 13:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 605 | 48.9% | 50.2% | -99.30 | -0.164 | +3.29 / -3.47 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 674 | 49.0% | 49.3% | -51.33 | -0.076 | +4.20 / -4.17 | 12 |
| fair_10 | 591 | 48.4% | 45.4% | +152.15 | +0.257 | +4.56 / -3.77 | 12 |
| fair_fav | 614 | 67.9% | 65.5% | +120.33 | +0.196 | +3.25 / -6.26 | 4 |
| late_favorite | 267 | 88.4% | 87.3% | +23.80 | +0.089 | +1.23 / -8.62 | 2 |
| maker_fav | 302 | 79.8% | 86.2% | -194.60 | -0.644 | +1.35 / -8.53 | 2 |
| momentum | 391 | 66.0% | 62.1% | +133.12 | +0.340 | +3.68 / -6.13 | 4 |
| pct_scalp | 569 | 39.5% | n/a | -100.49 | -0.177 | +1.59 / -1.33 | 11 |
| scalp | 254 | 39.0% | n/a | -82.99 | -0.327 | +0.94 / -1.14 | 15 |
| ALL | 4278 | 56.0% | n/a | -93.53 | -0.022 | +2.95 / -3.80 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
