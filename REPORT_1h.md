# BTC 1h paper trading report

Updated: 2026-12-09 12:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 105 | 53.3% | 53.5% | -5.82 | -0.055 | +3.44 / -4.05 | 4 |
| fair_03 | 115 | 43.5% | 43.9% | -10.15 | -0.088 | +5.09 / -4.07 | 14 |
| fair_10 | 101 | 36.6% | 44.5% | -84.06 | -0.832 | +4.49 / -3.91 | 12 |
| fair_fav | 110 | 62.7% | 63.1% | -9.12 | -0.083 | +3.50 / -6.12 | 8 |
| late_favorite | 58 | 84.5% | 86.0% | -10.23 | -0.176 | +1.34 / -8.45 | 2 |
| maker_fav | 76 | 80.3% | 85.0% | -35.80 | -0.471 | +1.49 / -8.45 | 3 |
| momentum | 71 | 54.9% | 60.4% | -42.09 | -0.593 | +3.91 / -6.08 | 4 |
| pct_scalp | 106 | 23.6% | n/a | -43.75 | -0.413 | +1.41 / -0.98 | 21 |
| scalp | 97 | 28.9% | n/a | -28.96 | -0.299 | +0.84 / -0.76 | 10 |
| ALL | 839 | 49.3% | n/a | -269.98 | -0.322 | +2.95 / -3.51 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
