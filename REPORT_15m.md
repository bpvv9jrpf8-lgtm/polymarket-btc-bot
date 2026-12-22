# BTC 15m paper trading report

Updated: 2026-12-22 11:16 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 24 | 58.3% | 58.9% | -2.59 | -0.108 | +3.97 / -5.82 | 3 |
| control_random | 1253 | 49.2% | 49.2% | -55.40 | -0.044 | +3.37 / -3.35 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1379 | 49.7% | 49.4% | -11.72 | -0.009 | +4.17 / -4.14 | 12 |
| fair_10 | 1191 | 48.3% | 45.0% | +337.08 | +0.283 | +4.60 / -3.74 | 13 |
| fair_fav | 1261 | 67.9% | 65.1% | +295.30 | +0.234 | +3.26 / -6.16 | 4 |
| late_favorite | 566 | 85.3% | 87.0% | -108.53 | -0.192 | +1.26 / -8.64 | 3 |
| maker_fav | 642 | 80.1% | 86.4% | -407.10 | -0.634 | +1.34 / -8.57 | 3 |
| momentum | 740 | 65.7% | 62.3% | +211.17 | +0.285 | +3.66 / -6.18 | 4 |
| pct_scalp | 1160 | 38.6% | n/a | -218.48 | -0.188 | +1.54 / -1.28 | 11 |
| scalp | 499 | 41.7% | n/a | -113.97 | -0.228 | +0.97 / -1.09 | 15 |
| ALL | 8719 | 56.0% | n/a | -83.29 | -0.010 | +2.95 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
