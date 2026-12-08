# BTC 1h paper trading report

Updated: 2026-12-08 07:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 85 | 52.9% | 54.3% | -14.58 | -0.172 | +3.28 / -4.05 | 4 |
| fair_03 | 91 | 41.8% | 42.2% | -8.34 | -0.092 | +5.26 / -3.93 | 14 |
| fair_10 | 81 | 33.3% | 43.3% | -83.94 | -1.036 | +4.36 / -3.74 | 12 |
| fair_fav | 87 | 63.2% | 63.3% | -4.38 | -0.050 | +3.49 / -6.13 | 8 |
| late_favorite | 44 | 81.8% | 86.2% | -20.57 | -0.468 | +1.32 / -8.49 | 2 |
| maker_fav | 59 | 78.0% | 85.1% | -42.30 | -0.717 | +1.48 / -8.48 | 3 |
| momentum | 56 | 60.7% | 61.2% | -5.44 | -0.097 | +3.78 / -6.09 | 2 |
| pct_scalp | 85 | 25.9% | n/a | -29.00 | -0.341 | +1.42 / -0.96 | 9 |
| scalp | 77 | 26.0% | n/a | -28.25 | -0.367 | +0.81 / -0.78 | 10 |
| ALL | 665 | 48.6% | n/a | -236.80 | -0.356 | +2.94 / -3.47 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
