# BTC 1h paper trading report

Updated: 2026-12-11 03:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 135 | 50.4% | 52.8% | -38.60 | -0.286 | +3.44 / -4.07 | 5 |
| fair_03 | 146 | 47.3% | 45.8% | +15.30 | +0.105 | +4.88 / -4.18 | 14 |
| fair_10 | 128 | 37.5% | 46.8% | -124.47 | -0.972 | +4.39 / -4.19 | 12 |
| fair_fav | 140 | 62.9% | 62.9% | -6.54 | -0.047 | +3.56 / -6.15 | 8 |
| late_favorite | 74 | 83.8% | 85.8% | -16.85 | -0.228 | +1.37 / -8.47 | 2 |
| maker_fav | 96 | 77.1% | 84.8% | -74.10 | -0.772 | +1.50 / -8.42 | 3 |
| momentum | 94 | 50.0% | 60.9% | -107.19 | -1.140 | +3.84 / -6.13 | 6 |
| pct_scalp | 134 | 23.9% | n/a | -54.59 | -0.407 | +1.41 / -0.98 | 21 |
| scalp | 123 | 27.6% | n/a | -39.32 | -0.320 | +0.79 / -0.74 | 10 |
| ALL | 1070 | 48.8% | n/a | -446.37 | -0.417 | +2.96 / -3.63 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
