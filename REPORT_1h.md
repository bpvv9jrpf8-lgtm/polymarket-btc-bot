# BTC 1h paper trading report

Updated: 2026-12-06 10:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 52 | 50.0% | 54.3% | -24.29 | -0.467 | +3.44 / -4.37 | 3 |
| fair_03 | 56 | 44.6% | 41.1% | +17.28 | +0.309 | +5.33 / -3.74 | 5 |
| fair_10 | 50 | 36.0% | 44.5% | -44.46 | -0.889 | +4.07 / -3.68 | 7 |
| fair_fav | 53 | 69.8% | 62.7% | +35.24 | +0.665 | +3.72 / -6.40 | 3 |
| late_favorite | 29 | 82.8% | 86.1% | -10.51 | -0.362 | +1.33 / -8.47 | 2 |
| maker_fav | 34 | 79.4% | 85.5% | -20.80 | -0.612 | +1.43 / -8.50 | 2 |
| momentum | 33 | 60.6% | 61.5% | -4.51 | -0.137 | +3.75 / -6.11 | 2 |
| pct_scalp | 53 | 26.4% | n/a | -18.55 | -0.350 | +1.40 / -0.98 | 9 |
| scalp | 47 | 27.7% | n/a | -18.12 | -0.385 | +0.82 / -0.85 | 7 |
| ALL | 407 | 50.1% | n/a | -88.71 | -0.218 | +2.99 / -3.44 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
