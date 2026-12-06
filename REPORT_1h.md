# BTC 1h paper trading report

Updated: 2026-12-06 21:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 60 | 50.0% | 55.0% | -32.17 | -0.536 | +3.28 / -4.35 | 4 |
| fair_03 | 65 | 44.6% | 42.5% | +10.55 | +0.162 | +5.11 / -3.83 | 5 |
| fair_10 | 59 | 35.6% | 43.2% | -47.53 | -0.806 | +4.21 / -3.58 | 7 |
| fair_fav | 62 | 69.4% | 62.5% | +39.53 | +0.638 | +3.66 / -6.20 | 3 |
| late_favorite | 30 | 83.3% | 86.1% | -9.14 | -0.305 | +1.33 / -8.47 | 2 |
| maker_fav | 41 | 80.5% | 85.6% | -20.90 | -0.510 | +1.42 / -8.46 | 2 |
| momentum | 39 | 61.5% | 61.3% | -1.00 | -0.026 | +3.75 / -6.06 | 2 |
| pct_scalp | 62 | 29.0% | n/a | -17.40 | -0.281 | +1.42 / -0.98 | 9 |
| scalp | 55 | 27.3% | n/a | -21.50 | -0.391 | +0.86 / -0.86 | 7 |
| ALL | 473 | 50.3% | n/a | -99.56 | -0.210 | +2.94 / -3.41 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
