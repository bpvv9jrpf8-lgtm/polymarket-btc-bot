# BTC 1h paper trading report

Updated: 2026-12-05 11:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 33 | 51.5% | 53.6% | -8.24 | -0.250 | +3.72 / -4.47 | 3 |
| fair_03 | 37 | 45.9% | 39.7% | +21.38 | +0.578 | +5.70 / -3.77 | 5 |
| fair_10 | 33 | 39.4% | 47.2% | -27.18 | -0.824 | +4.18 / -4.08 | 7 |
| fair_fav | 36 | 61.1% | 65.3% | -16.71 | -0.464 | +3.42 / -6.57 | 3 |
| late_favorite | 20 | 75.0% | 85.6% | -21.71 | -1.085 | +1.38 / -8.47 | 2 |
| maker_fav | 23 | 69.6% | 85.3% | -36.30 | -1.578 | +1.45 / -8.50 | 2 |
| momentum | 21 | 57.1% | 62.2% | -11.62 | -0.553 | +3.68 / -6.19 | 2 |
| pct_scalp | 36 | 30.6% | n/a | -7.48 | -0.208 | +1.46 / -0.94 | 9 |
| scalp | 31 | 19.4% | n/a | -13.56 | -0.437 | +1.05 / -0.79 | 7 |
| ALL | 270 | 47.8% | n/a | -121.41 | -0.450 | +3.10 / -3.70 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
