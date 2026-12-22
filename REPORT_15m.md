# BTC 15m paper trading report

Updated: 2026-12-22 22:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 25 | 60.0% | 58.7% | +2.06 | +0.082 | +4.02 / -5.82 | 3 |
| control_random | 1294 | 48.9% | 49.3% | -95.09 | -0.073 | +3.34 / -3.34 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1423 | 49.7% | 49.3% | -12.87 | -0.009 | +4.18 / -4.14 | 12 |
| fair_10 | 1231 | 47.9% | 44.8% | +331.16 | +0.269 | +4.62 / -3.74 | 13 |
| fair_fav | 1300 | 67.9% | 65.0% | +316.48 | +0.243 | +3.27 / -6.16 | 4 |
| late_favorite | 583 | 85.6% | 87.0% | -95.94 | -0.165 | +1.26 / -8.65 | 3 |
| maker_fav | 669 | 80.3% | 86.4% | -410.10 | -0.613 | +1.34 / -8.57 | 3 |
| momentum | 764 | 66.1% | 62.3% | +253.90 | +0.332 | +3.67 / -6.18 | 4 |
| pct_scalp | 1198 | 38.4% | n/a | -233.86 | -0.195 | +1.55 / -1.28 | 11 |
| scalp | 519 | 41.8% | n/a | -113.03 | -0.218 | +0.99 / -1.09 | 15 |
| ALL | 9010 | 56.0% | n/a | -66.34 | -0.007 | +2.95 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
