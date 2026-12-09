# BTC 1h paper trading report

Updated: 2026-12-09 23:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 114 | 52.6% | 53.1% | -9.35 | -0.082 | +3.47 / -4.03 | 4 |
| fair_03 | 124 | 46.0% | 44.2% | +16.35 | +0.132 | +5.03 / -4.03 | 14 |
| fair_10 | 110 | 35.5% | 45.0% | -109.56 | -0.996 | +4.46 / -3.99 | 12 |
| fair_fav | 118 | 62.7% | 63.0% | -8.40 | -0.071 | +3.53 / -6.13 | 8 |
| late_favorite | 63 | 82.5% | 85.9% | -22.86 | -0.363 | +1.35 / -8.48 | 2 |
| maker_fav | 83 | 78.3% | 84.9% | -54.90 | -0.661 | +1.49 / -8.44 | 3 |
| momentum | 79 | 51.9% | 60.6% | -72.67 | -0.920 | +3.87 / -6.09 | 6 |
| pct_scalp | 114 | 22.8% | n/a | -48.96 | -0.429 | +1.41 / -0.97 | 21 |
| scalp | 105 | 27.6% | n/a | -34.44 | -0.328 | +0.82 / -0.77 | 10 |
| ALL | 910 | 48.7% | n/a | -344.80 | -0.379 | +2.97 / -3.56 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
