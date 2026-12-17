# BTC 15m paper trading report

Updated: 2026-12-17 16:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 14 | 64.3% | 58.8% | +7.01 | +0.501 | +3.95 / -5.71 | 2 |
| control_random | 931 | 48.7% | 49.6% | -116.76 | -0.125 | +3.31 / -3.38 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1034 | 49.7% | 49.3% | -2.22 | -0.002 | +4.18 / -4.13 | 12 |
| fair_10 | 903 | 48.0% | 45.0% | +229.69 | +0.254 | +4.58 / -3.73 | 13 |
| fair_fav | 943 | 67.9% | 65.0% | +227.79 | +0.242 | +3.28 / -6.19 | 4 |
| late_favorite | 404 | 87.4% | 87.0% | +4.04 | +0.010 | +1.26 / -8.64 | 2 |
| maker_fav | 482 | 80.7% | 86.4% | -274.50 | -0.570 | +1.34 / -8.55 | 3 |
| momentum | 563 | 65.9% | 62.5% | +165.80 | +0.294 | +3.65 / -6.19 | 4 |
| pct_scalp | 873 | 40.0% | n/a | -136.38 | -0.156 | +1.56 / -1.30 | 11 |
| scalp | 386 | 41.7% | n/a | -102.25 | -0.265 | +0.95 / -1.14 | 15 |
| ALL | 6535 | 56.2% | n/a | -2.06 | -0.000 | +2.94 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
