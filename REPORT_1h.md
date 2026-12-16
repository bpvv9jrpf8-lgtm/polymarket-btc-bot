# BTC 1h paper trading report

Updated: 2026-12-16 00:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 211 | 50.2% | 51.8% | -41.55 | -0.197 | +3.27 / -3.70 | 5 |
| fair_03 | 231 | 45.0% | 46.7% | -49.65 | -0.215 | +4.62 / -4.17 | 14 |
| fair_10 | 202 | 38.1% | 45.0% | -146.77 | -0.727 | +4.25 / -3.79 | 12 |
| fair_fav | 218 | 65.1% | 63.3% | +29.90 | +0.137 | +3.49 / -6.13 | 8 |
| late_favorite | 114 | 87.7% | 86.1% | +15.80 | +0.139 | +1.34 / -8.43 | 2 |
| maker_fav | 148 | 83.1% | 85.0% | -28.00 | -0.189 | +1.48 / -8.41 | 3 |
| momentum | 151 | 56.3% | 61.1% | -80.45 | -0.533 | +3.76 / -6.07 | 6 |
| pct_scalp | 208 | 24.5% | n/a | -82.57 | -0.397 | +1.35 / -0.96 | 21 |
| scalp | 185 | 31.9% | n/a | -49.71 | -0.269 | +0.73 / -0.73 | 12 |
| ALL | 1669 | 50.8% | n/a | -429.24 | -0.257 | +2.83 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
