# BTC 1h paper trading report

Updated: 2026-12-08 01:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 80 | 55.0% | 55.5% | -7.37 | -0.092 | +3.14 / -4.05 | 4 |
| fair_03 | 86 | 39.5% | 42.4% | -28.40 | -0.330 | +5.13 / -3.90 | 14 |
| fair_10 | 76 | 31.6% | 42.8% | -88.72 | -1.167 | +4.33 / -3.70 | 12 |
| fair_fav | 82 | 65.9% | 63.3% | +17.25 | +0.210 | +3.48 / -6.10 | 4 |
| late_favorite | 39 | 82.1% | 86.2% | -17.05 | -0.437 | +1.33 / -8.53 | 2 |
| maker_fav | 56 | 78.6% | 85.1% | -36.80 | -0.657 | +1.48 / -8.48 | 3 |
| momentum | 51 | 62.7% | 61.1% | +5.71 | +0.112 | +3.78 / -6.07 | 2 |
| pct_scalp | 80 | 27.5% | n/a | -24.21 | -0.303 | +1.42 / -0.96 | 9 |
| scalp | 73 | 24.7% | n/a | -28.14 | -0.385 | +0.84 / -0.79 | 10 |
| ALL | 623 | 48.8% | n/a | -207.73 | -0.333 | +2.89 / -3.41 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
