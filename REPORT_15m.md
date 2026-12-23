# BTC 15m paper trading report

Updated: 2026-12-23 16:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 61.5% | 58.8% | +5.91 | +0.227 | +4.01 / -5.82 | 3 |
| control_random | 1332 | 49.2% | 49.2% | -45.34 | -0.034 | +3.36 / -3.33 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1467 | 49.8% | 49.3% | +6.27 | +0.004 | +4.18 / -4.14 | 12 |
| fair_10 | 1268 | 48.0% | 44.7% | +365.51 | +0.288 | +4.64 / -3.73 | 13 |
| fair_fav | 1341 | 68.2% | 65.0% | +367.96 | +0.274 | +3.27 / -6.16 | 4 |
| late_favorite | 601 | 85.4% | 87.0% | -112.17 | -0.187 | +1.26 / -8.64 | 3 |
| maker_fav | 690 | 80.3% | 86.4% | -420.90 | -0.610 | +1.34 / -8.57 | 3 |
| momentum | 789 | 66.3% | 62.2% | +280.89 | +0.356 | +3.67 / -6.17 | 4 |
| pct_scalp | 1237 | 38.6% | n/a | -229.57 | -0.186 | +1.55 / -1.28 | 11 |
| scalp | 532 | 42.1% | n/a | -112.84 | -0.212 | +0.98 / -1.08 | 15 |
| ALL | 9287 | 56.2% | n/a | +96.67 | +0.010 | +2.95 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
