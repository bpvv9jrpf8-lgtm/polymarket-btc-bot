# BTC 15m paper trading report

Updated: 2026-12-29 10:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 31 | 54.8% | 58.1% | -11.74 | -0.379 | +4.00 / -5.70 | 3 |
| control_random | 1712 | 49.4% | 49.4% | -70.49 | -0.041 | +3.36 / -3.36 | 12 |
| fade | 9 | 22.2% | 22.7% | -0.73 | -0.081 | +7.51 / -2.25 | 5 |
| fair_03 | 1878 | 50.4% | 49.2% | +139.22 | +0.074 | +4.20 / -4.12 | 12 |
| fair_10 | 1635 | 49.8% | 45.1% | +711.86 | +0.435 | +4.61 / -3.72 | 13 |
| fair_fav | 1717 | 68.1% | 64.9% | +468.60 | +0.273 | +3.28 / -6.15 | 5 |
| late_favorite | 786 | 85.9% | 87.0% | -103.11 | -0.131 | +1.27 / -8.63 | 3 |
| maker_fav | 889 | 80.8% | 86.3% | -490.50 | -0.552 | +1.36 / -8.57 | 3 |
| momentum | 974 | 66.6% | 62.4% | +368.25 | +0.378 | +3.67 / -6.20 | 4 |
| pct_scalp | 1572 | 37.6% | n/a | -358.78 | -0.228 | +1.55 / -1.30 | 12 |
| scalp | 653 | 45.5% | n/a | -67.07 | -0.103 | +1.06 / -1.08 | 15 |
| ALL | 11856 | 56.7% | n/a | +585.51 | +0.049 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
