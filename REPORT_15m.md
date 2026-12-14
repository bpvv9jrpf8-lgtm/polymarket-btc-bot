# BTC 15m paper trading report

Updated: 2026-12-14 17:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 761 | 48.8% | 49.7% | -98.91 | -0.130 | +3.30 / -3.39 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 847 | 48.9% | 49.5% | -89.84 | -0.106 | +4.14 / -4.17 | 12 |
| fair_10 | 742 | 48.7% | 45.5% | +198.06 | +0.267 | +4.52 / -3.77 | 13 |
| fair_fav | 769 | 67.8% | 65.3% | +157.56 | +0.205 | +3.25 / -6.20 | 4 |
| late_favorite | 329 | 88.4% | 87.1% | +35.52 | +0.108 | +1.25 / -8.62 | 2 |
| maker_fav | 390 | 81.3% | 86.4% | -198.20 | -0.508 | +1.34 / -8.54 | 3 |
| momentum | 463 | 65.9% | 62.3% | +142.89 | +0.309 | +3.66 / -6.16 | 4 |
| pct_scalp | 715 | 39.7% | n/a | -123.28 | -0.172 | +1.56 / -1.32 | 11 |
| scalp | 311 | 40.5% | n/a | -89.32 | -0.287 | +0.95 / -1.13 | 15 |
| ALL | 5338 | 56.1% | n/a | -59.75 | -0.011 | +2.92 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
