# BTC 1h paper trading report

Updated: 2026-12-09 17:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 109 | 53.2% | 53.0% | -2.07 | -0.019 | +3.52 / -4.04 | 4 |
| fair_03 | 119 | 45.4% | 44.2% | +8.45 | +0.071 | +5.06 / -4.07 | 14 |
| fair_10 | 105 | 35.2% | 44.9% | -105.75 | -1.007 | +4.49 / -4.00 | 12 |
| fair_fav | 114 | 63.2% | 63.0% | -2.92 | -0.026 | +3.53 / -6.13 | 8 |
| late_favorite | 60 | 83.3% | 86.1% | -18.27 | -0.305 | +1.33 / -8.49 | 2 |
| maker_fav | 79 | 79.7% | 85.0% | -41.30 | -0.523 | +1.49 / -8.46 | 3 |
| momentum | 75 | 53.3% | 60.5% | -57.08 | -0.761 | +3.89 / -6.08 | 6 |
| pct_scalp | 110 | 23.6% | n/a | -44.96 | -0.409 | +1.41 / -0.97 | 21 |
| scalp | 101 | 27.7% | n/a | -31.45 | -0.311 | +0.84 / -0.75 | 10 |
| ALL | 872 | 49.1% | n/a | -295.35 | -0.339 | +2.98 / -3.54 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
