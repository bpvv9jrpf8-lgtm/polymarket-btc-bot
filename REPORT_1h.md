# BTC 1h paper trading report

Updated: 2026-12-18 21:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 264 | 51.5% | 51.7% | -15.73 | -0.060 | +3.28 / -3.61 | 5 |
| fair_03 | 287 | 46.3% | 46.0% | -1.90 | -0.007 | +4.76 / -4.12 | 14 |
| fair_10 | 249 | 39.0% | 44.0% | -136.76 | -0.549 | +4.36 / -3.68 | 12 |
| fair_fav | 269 | 63.2% | 63.0% | -7.95 | -0.030 | +3.49 / -6.08 | 8 |
| late_favorite | 138 | 87.0% | 86.2% | +7.13 | +0.052 | +1.33 / -8.44 | 2 |
| maker_fav | 187 | 82.9% | 85.0% | -39.10 | -0.209 | +1.48 / -8.40 | 3 |
| momentum | 184 | 56.0% | 61.2% | -104.26 | -0.567 | +3.76 / -6.07 | 6 |
| pct_scalp | 258 | 27.9% | n/a | -81.66 | -0.317 | +1.36 / -0.96 | 21 |
| scalp | 225 | 32.0% | n/a | -61.32 | -0.273 | +0.71 / -0.74 | 12 |
| ALL | 2063 | 51.4% | n/a | -434.26 | -0.210 | +2.86 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
