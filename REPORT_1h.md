# BTC 1h paper trading report

Updated: 2026-12-14 23:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 202 | 50.5% | 52.1% | -40.07 | -0.198 | +3.24 / -3.71 | 5 |
| fair_03 | 221 | 45.2% | 46.7% | -43.19 | -0.195 | +4.66 / -4.21 | 14 |
| fair_10 | 193 | 38.9% | 45.3% | -132.59 | -0.687 | +4.25 / -3.83 | 12 |
| fair_fav | 210 | 63.8% | 63.4% | -0.81 | -0.004 | +3.47 / -6.13 | 8 |
| late_favorite | 110 | 88.2% | 86.1% | +20.00 | +0.182 | +1.34 / -8.45 | 2 |
| maker_fav | 140 | 82.9% | 85.0% | -30.00 | -0.214 | +1.48 / -8.42 | 3 |
| momentum | 144 | 57.6% | 61.2% | -57.81 | -0.401 | +3.77 / -6.07 | 6 |
| pct_scalp | 201 | 24.9% | n/a | -77.96 | -0.388 | +1.36 / -0.97 | 21 |
| scalp | 178 | 30.3% | n/a | -51.83 | -0.291 | +0.73 / -0.74 | 12 |
| ALL | 1600 | 50.7% | n/a | -410.51 | -0.257 | +2.84 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
