# BTC 1h paper trading report

Updated: 2026-12-24 09:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 6 | 100.0% | 60.3% | +23.51 | +3.918 | +3.92 / +0.00 | 0 |
| control_random | 362 | 52.8% | 51.6% | +28.76 | +0.079 | +3.29 / -3.50 | 6 |
| fair_03 | 395 | 44.6% | 45.7% | -62.45 | -0.158 | +4.70 / -4.07 | 14 |
| fair_10 | 338 | 41.1% | 44.3% | -121.07 | -0.358 | +4.38 / -3.67 | 12 |
| fair_fav | 371 | 62.0% | 63.2% | -61.29 | -0.165 | +3.44 / -6.04 | 8 |
| late_favorite | 188 | 87.8% | 86.4% | +21.86 | +0.116 | +1.30 / -8.38 | 2 |
| maker_fav | 259 | 84.2% | 85.1% | -24.00 | -0.093 | +1.47 / -8.42 | 3 |
| momentum | 246 | 55.7% | 61.4% | -153.06 | -0.622 | +3.74 / -6.10 | 7 |
| pct_scalp | 352 | 30.7% | n/a | -88.73 | -0.252 | +1.35 / -0.96 | 21 |
| scalp | 308 | 32.5% | n/a | -82.00 | -0.266 | +0.72 / -0.74 | 12 |
| ALL | 2825 | 52.0% | n/a | -518.47 | -0.184 | +2.82 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
