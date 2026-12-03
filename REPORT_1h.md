# BTC 1h paper trading report

Updated: 2026-12-03 13:56 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 2 | 100.0% | 40.0% | +11.90 | +5.950 | +5.95 / +0.00 | 0 |
| fair_03 | 4 | 50.0% | 30.8% | +7.53 | +1.884 | +6.91 / -3.14 | 1 |
| fair_10 | 4 | 0.0% | 37.8% | -15.28 | -3.819 | +0.00 / -3.82 | 4 |
| fair_fav | 4 | 50.0% | 66.5% | -6.77 | -1.693 | +3.80 / -7.19 | 1 |
| late_favorite | 2 | 50.0% | 81.5% | -6.36 | -3.181 | +1.77 / -8.13 | 1 |
| maker_fav | 2 | 50.0% | 84.0% | -6.80 | -3.400 | +1.60 / -8.40 | 1 |
| momentum | 2 | 50.0% | 65.5% | -3.19 | -1.597 | +2.96 / -6.15 | 1 |
| pct_scalp | 5 | 40.0% | n/a | +0.74 | +0.147 | +1.52 / -0.77 | 3 |
| scalp | 4 | 0.0% | n/a | -2.87 | -0.717 | +0.00 / -0.72 | 4 |
| ALL | 29 | 37.9% | n/a | -21.10 | -0.728 | +3.88 / -3.54 | 5 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
