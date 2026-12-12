# BTC 15m paper trading report

Updated: 2026-12-12 02:16 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 66.7% | 61.2% | +4.46 | +0.495 | +3.77 / -6.05 | 1 |
| control_random | 565 | 49.2% | 50.4% | -85.14 | -0.151 | +3.28 / -3.48 | 12 |
| fair_03 | 630 | 48.6% | 49.0% | -57.04 | -0.091 | +4.22 / -4.16 | 12 |
| fair_10 | 551 | 47.9% | 45.1% | +130.59 | +0.237 | +4.59 / -3.76 | 12 |
| fair_fav | 574 | 67.6% | 65.5% | +94.81 | +0.165 | +3.25 / -6.26 | 4 |
| late_favorite | 248 | 88.7% | 87.2% | +31.02 | +0.125 | +1.24 / -8.61 | 2 |
| maker_fav | 280 | 79.3% | 86.2% | -193.60 | -0.691 | +1.36 / -8.53 | 2 |
| momentum | 372 | 65.3% | 61.9% | +107.92 | +0.290 | +3.69 / -6.12 | 4 |
| pct_scalp | 530 | 39.4% | n/a | -99.35 | -0.187 | +1.59 / -1.35 | 11 |
| scalp | 238 | 38.7% | n/a | -83.85 | -0.352 | +0.93 / -1.16 | 15 |
| ALL | 3997 | 55.7% | n/a | -150.17 | -0.038 | +2.96 / -3.81 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
