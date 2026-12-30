# BTC 1h paper trading report

Updated: 2026-12-30 21:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 77.8% | 58.2% | +17.15 | +1.906 | +3.91 / -5.10 | 1 |
| control_random | 484 | 51.2% | 50.5% | +18.31 | +0.038 | +3.28 / -3.37 | 9 |
| fair_03 | 518 | 45.0% | 45.9% | -72.19 | -0.139 | +4.67 / -4.07 | 15 |
| fair_10 | 451 | 45.5% | 45.0% | +2.50 | +0.006 | +4.31 / -3.58 | 12 |
| fair_fav | 487 | 62.6% | 62.9% | -37.06 | -0.076 | +3.48 / -6.03 | 8 |
| late_favorite | 264 | 87.5% | 86.0% | +32.88 | +0.125 | +1.34 / -8.37 | 2 |
| maker_fav | 346 | 83.8% | 85.0% | -39.70 | -0.115 | +1.49 / -8.42 | 3 |
| momentum | 333 | 59.8% | 61.9% | -86.72 | -0.260 | +3.71 / -6.15 | 7 |
| pct_scalp | 465 | 28.6% | n/a | -145.18 | -0.312 | +1.35 / -0.98 | 25 |
| scalp | 412 | 33.0% | n/a | -104.36 | -0.253 | +0.73 / -0.74 | 12 |
| ALL | 3769 | 52.7% | n/a | -414.37 | -0.110 | +2.83 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
