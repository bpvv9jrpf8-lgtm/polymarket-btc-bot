# BTC 1h paper trading report

Updated: 2026-12-08 13:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 90 | 54.4% | 54.7% | -5.39 | -0.060 | +3.29 / -4.06 | 4 |
| fair_03 | 96 | 41.7% | 43.2% | -18.66 | -0.194 | +5.14 / -4.00 | 14 |
| fair_10 | 85 | 34.1% | 43.9% | -86.94 | -1.023 | +4.40 / -3.83 | 12 |
| fair_fav | 92 | 63.0% | 63.2% | -5.80 | -0.063 | +3.49 / -6.12 | 8 |
| late_favorite | 48 | 83.3% | 86.3% | -15.27 | -0.318 | +1.32 / -8.49 | 2 |
| maker_fav | 64 | 78.1% | 85.1% | -44.80 | -0.700 | +1.47 / -8.46 | 3 |
| momentum | 59 | 57.6% | 61.3% | -24.28 | -0.412 | +3.78 / -6.11 | 4 |
| pct_scalp | 89 | 24.7% | n/a | -32.90 | -0.370 | +1.42 / -0.96 | 12 |
| scalp | 81 | 25.9% | n/a | -30.05 | -0.371 | +0.80 / -0.78 | 10 |
| ALL | 704 | 48.7% | n/a | -264.08 | -0.375 | +2.91 / -3.50 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
