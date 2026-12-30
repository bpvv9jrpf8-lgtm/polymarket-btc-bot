# BTC 1h paper trading report

Updated: 2026-12-30 03:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 469 | 51.2% | 50.6% | +10.09 | +0.022 | +3.27 / -3.38 | 9 |
| fair_03 | 503 | 44.9% | 45.9% | -73.10 | -0.145 | +4.67 / -4.07 | 15 |
| fair_10 | 437 | 45.5% | 44.9% | +11.17 | +0.026 | +4.33 / -3.57 | 12 |
| fair_fav | 473 | 63.0% | 63.0% | -23.17 | -0.049 | +3.47 / -6.04 | 8 |
| late_favorite | 253 | 87.0% | 86.0% | +17.55 | +0.069 | +1.33 / -8.37 | 2 |
| maker_fav | 337 | 84.0% | 85.0% | -34.20 | -0.101 | +1.49 / -8.42 | 3 |
| momentum | 321 | 60.1% | 61.7% | -67.16 | -0.209 | +3.72 / -6.14 | 7 |
| pct_scalp | 451 | 29.0% | n/a | -136.68 | -0.303 | +1.35 / -0.98 | 25 |
| scalp | 398 | 32.7% | n/a | -102.00 | -0.256 | +0.73 / -0.73 | 12 |
| ALL | 3650 | 52.8% | n/a | -375.70 | -0.103 | +2.84 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
