# BTC 15m paper trading report

Updated: 2026-12-04 01:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 63.0% | +3.65 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 32 | 50.0% | 49.3% | +1.07 | +0.033 | +3.02 / -2.96 | 4 |
| fair_03 | 43 | 46.5% | 44.9% | +5.07 | +0.118 | +4.45 / -3.65 | 6 |
| fair_10 | 36 | 52.8% | 43.9% | +30.42 | +0.845 | +4.58 / -3.33 | 3 |
| fair_fav | 34 | 73.5% | 66.1% | +23.70 | +0.697 | +3.14 / -6.08 | 3 |
| late_favorite | 16 | 81.2% | 87.4% | -10.26 | -0.641 | +1.24 / -8.79 | 1 |
| maker_fav | 16 | 81.2% | 84.9% | -5.90 | -0.369 | +1.46 / -8.30 | 1 |
| momentum | 22 | 72.7% | 61.4% | +23.94 | +1.088 | +3.91 / -6.43 | 2 |
| pct_scalp | 35 | 51.4% | n/a | +3.34 | +0.095 | +1.68 / -1.58 | 5 |
| scalp | 11 | 54.5% | n/a | -2.33 | -0.211 | +0.81 / -1.44 | 2 |
| ALL | 246 | 59.8% | n/a | +72.71 | +0.296 | +2.99 / -3.70 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
