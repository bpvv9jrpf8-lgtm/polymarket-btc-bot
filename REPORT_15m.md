# BTC 15m paper trading report

Updated: 2026-12-11 15:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 66.7% | 61.2% | +4.46 | +0.495 | +3.77 / -6.05 | 1 |
| control_random | 527 | 50.3% | 50.8% | -46.08 | -0.087 | +3.29 / -3.51 | 12 |
| fair_03 | 587 | 49.1% | 48.9% | -17.96 | -0.031 | +4.24 / -4.14 | 11 |
| fair_10 | 514 | 48.4% | 44.9% | +157.72 | +0.307 | +4.63 / -3.75 | 12 |
| fair_fav | 533 | 67.4% | 65.5% | +74.36 | +0.140 | +3.25 / -6.28 | 4 |
| late_favorite | 228 | 88.6% | 87.2% | +27.36 | +0.120 | +1.24 / -8.60 | 2 |
| maker_fav | 256 | 78.1% | 86.2% | -207.90 | -0.812 | +1.35 / -8.53 | 2 |
| momentum | 354 | 64.4% | 61.9% | +71.09 | +0.201 | +3.69 / -6.10 | 4 |
| pct_scalp | 494 | 39.5% | n/a | -94.57 | -0.191 | +1.59 / -1.35 | 11 |
| scalp | 224 | 38.4% | n/a | -79.13 | -0.353 | +0.94 / -1.16 | 15 |
| ALL | 3726 | 55.8% | n/a | -110.67 | -0.030 | +2.98 / -3.82 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
