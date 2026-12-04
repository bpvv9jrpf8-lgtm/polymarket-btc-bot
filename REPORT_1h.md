# BTC 1h paper trading report

Updated: 2026-12-04 07:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 11 | 45.5% | 57.9% | -14.13 | -1.285 | +4.06 / -5.74 | 3 |
| fair_03 | 14 | 42.9% | 32.9% | +13.41 | +0.958 | +6.12 / -2.92 | 4 |
| fair_10 | 12 | 41.7% | 44.1% | -3.42 | -0.285 | +5.17 / -4.18 | 7 |
| fair_fav | 14 | 71.4% | 66.2% | +6.68 | +0.477 | +3.51 / -7.12 | 1 |
| late_favorite | 7 | 57.1% | 85.3% | -19.88 | -2.840 | +1.28 / -8.33 | 2 |
| maker_fav | 8 | 50.0% | 86.4% | -29.10 | -3.638 | +1.05 / -8.32 | 2 |
| momentum | 6 | 50.0% | 61.7% | -7.29 | -1.215 | +3.45 / -5.88 | 1 |
| pct_scalp | 14 | 42.9% | n/a | +1.41 | +0.101 | +1.38 / -0.86 | 4 |
| scalp | 12 | 8.3% | n/a | -6.82 | -0.568 | +1.70 / -0.77 | 7 |
| ALL | 98 | 44.9% | n/a | -59.14 | -0.604 | +3.36 / -3.83 | 5 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
