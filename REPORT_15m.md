# BTC 15m paper trading report

Updated: 2026-12-04 12:46 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 63.0% | +3.65 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 71 | 57.7% | 51.4% | +42.80 | +0.603 | +3.32 / -3.11 | 4 |
| fair_03 | 85 | 48.2% | 47.6% | +1.70 | +0.020 | +4.26 / -3.93 | 6 |
| fair_10 | 72 | 52.8% | 45.1% | +52.49 | +0.729 | +4.53 / -3.52 | 3 |
| fair_fav | 71 | 69.0% | 66.3% | +16.00 | +0.225 | +3.13 / -6.25 | 3 |
| late_favorite | 34 | 82.4% | 87.4% | -17.77 | -0.523 | +1.21 / -8.61 | 1 |
| maker_fav | 34 | 79.4% | 86.0% | -22.50 | -0.662 | +1.37 / -8.50 | 1 |
| momentum | 45 | 62.2% | 61.0% | +3.31 | +0.074 | +3.91 / -6.24 | 2 |
| pct_scalp | 70 | 47.1% | n/a | +2.45 | +0.035 | +1.63 / -1.38 | 5 |
| scalp | 31 | 35.5% | n/a | -14.58 | -0.470 | +0.89 / -1.22 | 10 |
| ALL | 514 | 57.8% | n/a | +67.54 | +0.131 | +2.98 / -3.76 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
