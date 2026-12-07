# BTC 15m paper trading report

Updated: 2026-12-07 03:16 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 75.0% | 58.8% | +6.30 | +1.575 | +4.02 / -5.75 | 1 |
| control_random | 260 | 55.0% | 52.5% | +55.98 | +0.215 | +3.16 / -3.38 | 6 |
| fair_03 | 294 | 45.9% | 46.2% | -22.20 | -0.076 | +4.38 / -3.86 | 11 |
| fair_10 | 254 | 46.1% | 42.6% | +77.34 | +0.304 | +4.76 / -3.50 | 12 |
| fair_fav | 255 | 65.9% | 66.5% | -27.57 | -0.108 | +3.08 / -6.26 | 4 |
| late_favorite | 107 | 88.8% | 87.1% | +15.43 | +0.144 | +1.25 / -8.58 | 1 |
| maker_fav | 124 | 81.5% | 86.3% | -59.70 | -0.481 | +1.36 / -8.56 | 2 |
| momentum | 163 | 62.6% | 61.2% | +14.04 | +0.086 | +3.74 / -6.03 | 4 |
| pct_scalp | 238 | 44.1% | n/a | -14.00 | -0.059 | +1.60 / -1.37 | 10 |
| scalp | 104 | 48.1% | n/a | -17.13 | -0.165 | +0.88 / -1.13 | 10 |
| ALL | 1803 | 56.5% | n/a | +28.49 | +0.016 | +2.92 / -3.76 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
