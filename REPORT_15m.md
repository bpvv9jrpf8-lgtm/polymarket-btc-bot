# BTC 15m paper trading report

Updated: 2026-12-22 17:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 25 | 60.0% | 58.7% | +2.06 | +0.082 | +4.02 / -5.82 | 3 |
| control_random | 1274 | 49.1% | 49.3% | -72.13 | -0.057 | +3.36 / -3.34 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1401 | 49.8% | 49.4% | -17.71 | -0.013 | +4.16 / -4.14 | 12 |
| fair_10 | 1211 | 48.0% | 44.9% | +313.87 | +0.259 | +4.60 / -3.74 | 13 |
| fair_fav | 1281 | 67.9% | 65.0% | +311.24 | +0.243 | +3.27 / -6.15 | 4 |
| late_favorite | 577 | 85.4% | 87.0% | -103.79 | -0.180 | +1.26 / -8.65 | 3 |
| maker_fav | 655 | 80.3% | 86.4% | -398.90 | -0.609 | +1.34 / -8.57 | 3 |
| momentum | 753 | 66.0% | 62.3% | +242.43 | +0.322 | +3.67 / -6.18 | 4 |
| pct_scalp | 1179 | 38.4% | n/a | -228.91 | -0.194 | +1.55 / -1.28 | 11 |
| scalp | 511 | 41.7% | n/a | -115.80 | -0.227 | +0.98 / -1.09 | 15 |
| ALL | 8871 | 56.0% | n/a | -76.69 | -0.009 | +2.94 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
