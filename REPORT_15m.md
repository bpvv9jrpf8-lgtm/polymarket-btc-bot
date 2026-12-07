# BTC 15m paper trading report

Updated: 2026-12-07 14:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 75.0% | 58.8% | +6.30 | +1.575 | +4.02 / -5.75 | 1 |
| control_random | 302 | 54.6% | 52.2% | +63.52 | +0.210 | +3.22 / -3.42 | 6 |
| fair_03 | 337 | 46.3% | 46.1% | -6.73 | -0.020 | +4.42 / -3.85 | 11 |
| fair_10 | 295 | 46.1% | 42.7% | +89.01 | +0.302 | +4.76 / -3.51 | 12 |
| fair_fav | 293 | 65.5% | 65.9% | -24.48 | -0.084 | +3.14 / -6.21 | 4 |
| late_favorite | 120 | 89.2% | 87.1% | +22.62 | +0.188 | +1.25 / -8.58 | 1 |
| maker_fav | 141 | 82.3% | 86.3% | -56.90 | -0.404 | +1.35 / -8.55 | 2 |
| momentum | 195 | 62.6% | 61.5% | +10.52 | +0.054 | +3.73 / -6.09 | 4 |
| pct_scalp | 275 | 41.8% | n/a | -30.47 | -0.111 | +1.60 / -1.34 | 11 |
| scalp | 120 | 43.3% | n/a | -31.34 | -0.261 | +0.88 / -1.13 | 10 |
| ALL | 2082 | 55.9% | n/a | +42.04 | +0.020 | +2.97 / -3.72 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
