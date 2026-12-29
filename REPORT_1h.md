# BTC 1h paper trading report

Updated: 2026-12-29 04:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 450 | 51.6% | 50.8% | +18.15 | +0.040 | +3.27 / -3.40 | 9 |
| fair_03 | 484 | 44.6% | 45.8% | -77.50 | -0.160 | +4.69 / -4.07 | 15 |
| fair_10 | 421 | 45.1% | 44.9% | -8.66 | -0.021 | +4.33 / -3.60 | 12 |
| fair_fav | 455 | 62.2% | 63.0% | -58.23 | -0.128 | +3.47 / -6.04 | 8 |
| late_favorite | 240 | 87.5% | 86.1% | +28.79 | +0.120 | +1.33 / -8.36 | 2 |
| maker_fav | 321 | 84.1% | 85.0% | -27.60 | -0.086 | +1.49 / -8.42 | 3 |
| momentum | 306 | 58.8% | 61.6% | -99.56 | -0.325 | +3.74 / -6.13 | 7 |
| pct_scalp | 432 | 28.9% | n/a | -130.47 | -0.302 | +1.35 / -0.98 | 25 |
| scalp | 380 | 33.2% | n/a | -95.47 | -0.251 | +0.73 / -0.74 | 12 |
| ALL | 3497 | 52.6% | n/a | -428.75 | -0.123 | +2.84 / -3.41 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
