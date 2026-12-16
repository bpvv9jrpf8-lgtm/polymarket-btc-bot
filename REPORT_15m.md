# BTC 15m paper trading report

Updated: 2026-12-16 00:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 63.6% | 59.6% | +3.86 | +0.351 | +3.75 / -5.60 | 1 |
| control_random | 799 | 48.7% | 49.8% | -113.50 | -0.142 | +3.31 / -3.41 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 890 | 49.2% | 49.5% | -66.75 | -0.075 | +4.16 / -4.18 | 12 |
| fair_10 | 783 | 48.3% | 45.6% | +176.88 | +0.226 | +4.51 / -3.78 | 13 |
| fair_fav | 811 | 67.6% | 65.3% | +151.55 | +0.187 | +3.26 / -6.22 | 4 |
| late_favorite | 350 | 88.3% | 87.1% | +33.52 | +0.096 | +1.25 / -8.64 | 2 |
| maker_fav | 414 | 80.7% | 86.4% | -237.00 | -0.572 | +1.34 / -8.56 | 3 |
| momentum | 486 | 65.8% | 62.3% | +146.69 | +0.302 | +3.66 / -6.16 | 4 |
| pct_scalp | 753 | 40.1% | n/a | -120.89 | -0.161 | +1.56 / -1.32 | 11 |
| scalp | 336 | 41.1% | n/a | -97.67 | -0.291 | +0.94 / -1.15 | 15 |
| ALL | 5634 | 56.1% | n/a | -125.64 | -0.022 | +2.92 / -3.79 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
