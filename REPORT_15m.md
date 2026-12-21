# BTC 15m paper trading report

Updated: 2026-12-21 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 22 | 59.1% | 59.0% | -0.99 | -0.045 | +3.91 / -5.76 | 3 |
| control_random | 1213 | 49.3% | 49.4% | -50.35 | -0.042 | +3.38 / -3.37 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1335 | 50.2% | 49.3% | +53.60 | +0.040 | +4.19 / -4.14 | 12 |
| fair_10 | 1158 | 48.9% | 45.1% | +388.63 | +0.336 | +4.60 / -3.75 | 13 |
| fair_fav | 1223 | 67.9% | 65.0% | +301.24 | +0.246 | +3.27 / -6.17 | 4 |
| late_favorite | 548 | 85.6% | 87.0% | -91.51 | -0.167 | +1.26 / -8.65 | 3 |
| maker_fav | 623 | 79.8% | 86.4% | -410.90 | -0.660 | +1.35 / -8.57 | 3 |
| momentum | 719 | 66.2% | 62.4% | +241.88 | +0.336 | +3.67 / -6.19 | 4 |
| pct_scalp | 1125 | 38.2% | n/a | -224.50 | -0.200 | +1.54 / -1.28 | 11 |
| scalp | 485 | 41.4% | n/a | -114.66 | -0.236 | +0.97 / -1.09 | 15 |
| ALL | 8455 | 56.2% | n/a | +83.39 | +0.010 | +2.96 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
