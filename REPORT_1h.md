# BTC 1h paper trading report

Updated: 2026-12-05 05:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 28 | 57.1% | 54.4% | +6.74 | +0.241 | +3.93 / -4.68 | 3 |
| fair_03 | 32 | 43.8% | 38.2% | +16.39 | +0.512 | +5.85 / -3.64 | 5 |
| fair_10 | 29 | 41.4% | 47.8% | -19.74 | -0.681 | +4.32 / -4.21 | 7 |
| fair_fav | 31 | 61.3% | 65.2% | -13.59 | -0.438 | +3.42 / -6.55 | 3 |
| late_favorite | 17 | 70.6% | 85.4% | -25.63 | -1.508 | +1.39 / -8.47 | 2 |
| maker_fav | 20 | 65.0% | 85.5% | -41.10 | -2.055 | +1.42 / -8.50 | 2 |
| momentum | 18 | 61.1% | 61.9% | -2.27 | -0.126 | +3.71 / -6.15 | 2 |
| pct_scalp | 31 | 29.0% | n/a | -7.12 | -0.230 | +1.46 / -0.92 | 9 |
| scalp | 28 | 14.3% | n/a | -13.97 | -0.499 | +1.10 / -0.76 | 7 |
| ALL | 234 | 47.0% | n/a | -100.28 | -0.429 | +3.23 / -3.67 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
