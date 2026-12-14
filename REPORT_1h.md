# BTC 1h paper trading report

Updated: 2026-12-14 00:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 184 | 50.0% | 53.0% | -62.91 | -0.342 | +3.19 / -3.87 | 5 |
| fair_03 | 202 | 47.0% | 46.8% | -4.53 | -0.022 | +4.68 / -4.20 | 14 |
| fair_10 | 178 | 39.3% | 46.4% | -134.35 | -0.755 | +4.22 / -3.98 | 12 |
| fair_fav | 193 | 63.7% | 63.1% | +2.63 | +0.014 | +3.52 / -6.14 | 8 |
| late_favorite | 102 | 87.3% | 86.0% | +9.89 | +0.097 | +1.35 / -8.45 | 2 |
| maker_fav | 130 | 81.5% | 85.0% | -44.60 | -0.343 | +1.49 / -8.42 | 3 |
| momentum | 132 | 55.3% | 61.2% | -84.13 | -0.637 | +3.77 / -6.09 | 6 |
| pct_scalp | 183 | 24.6% | n/a | -74.27 | -0.406 | +1.35 / -0.98 | 21 |
| scalp | 162 | 27.8% | n/a | -52.31 | -0.323 | +0.75 / -0.74 | 12 |
| ALL | 1467 | 50.4% | n/a | -440.83 | -0.300 | +2.86 / -3.51 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
