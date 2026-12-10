# BTC 15m paper trading report

Updated: 2026-12-10 05:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 71.4% | 61.0% | +6.96 | +0.994 | +3.81 / -6.05 | 1 |
| control_random | 437 | 50.6% | 51.3% | -45.07 | -0.103 | +3.20 / -3.49 | 12 |
| fair_03 | 488 | 49.2% | 48.6% | +8.48 | +0.017 | +4.28 / -4.11 | 11 |
| fair_10 | 427 | 46.6% | 44.6% | +66.65 | +0.156 | +4.60 / -3.73 | 12 |
| fair_fav | 439 | 66.3% | 65.6% | +9.31 | +0.021 | +3.22 / -6.26 | 4 |
| late_favorite | 181 | 88.4% | 87.1% | +19.42 | +0.107 | +1.24 / -8.55 | 1 |
| maker_fav | 207 | 77.8% | 86.2% | -174.20 | -0.842 | +1.35 / -8.51 | 2 |
| momentum | 293 | 63.1% | 61.8% | +24.21 | +0.083 | +3.69 / -6.10 | 4 |
| pct_scalp | 411 | 40.1% | n/a | -72.97 | -0.178 | +1.59 / -1.36 | 11 |
| scalp | 182 | 36.8% | n/a | -63.15 | -0.347 | +0.92 / -1.09 | 10 |
| ALL | 3072 | 55.1% | n/a | -220.37 | -0.072 | +2.97 / -3.81 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
