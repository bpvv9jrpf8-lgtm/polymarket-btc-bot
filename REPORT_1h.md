# BTC 1h paper trading report

Updated: 2026-12-09 00:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 98 | 54.1% | 54.1% | -4.32 | -0.044 | +3.37 / -4.06 | 4 |
| fair_03 | 105 | 43.8% | 43.5% | -1.60 | -0.015 | +5.17 / -4.06 | 14 |
| fair_10 | 93 | 35.5% | 44.4% | -87.02 | -0.936 | +4.45 / -3.90 | 12 |
| fair_fav | 101 | 63.4% | 62.6% | +3.15 | +0.031 | +3.58 / -6.10 | 8 |
| late_favorite | 53 | 83.0% | 86.2% | -18.09 | -0.341 | +1.32 / -8.45 | 2 |
| maker_fav | 69 | 79.7% | 84.9% | -36.10 | -0.523 | +1.50 / -8.46 | 3 |
| momentum | 66 | 56.1% | 60.8% | -34.53 | -0.523 | +3.84 / -6.09 | 4 |
| pct_scalp | 98 | 22.4% | n/a | -42.30 | -0.432 | +1.42 / -0.97 | 21 |
| scalp | 90 | 27.8% | n/a | -29.66 | -0.330 | +0.80 / -0.76 | 10 |
| ALL | 773 | 49.0% | n/a | -250.47 | -0.324 | +2.97 / -3.49 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
