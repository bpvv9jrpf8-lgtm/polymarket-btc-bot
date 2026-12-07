# BTC 1h paper trading report

Updated: 2026-12-07 20:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 76 | 52.6% | 55.0% | -20.59 | -0.271 | +3.13 / -4.05 | 4 |
| fair_03 | 82 | 40.2% | 42.0% | -18.50 | -0.226 | +5.09 / -3.81 | 12 |
| fair_10 | 72 | 31.9% | 41.9% | -74.35 | -1.033 | +4.23 / -3.50 | 11 |
| fair_fav | 78 | 69.2% | 63.6% | +40.65 | +0.521 | +3.48 / -6.14 | 3 |
| late_favorite | 36 | 86.1% | 86.2% | -1.08 | -0.030 | +1.33 / -8.47 | 2 |
| maker_fav | 52 | 82.7% | 85.2% | -12.80 | -0.246 | +1.47 / -8.46 | 2 |
| momentum | 49 | 63.3% | 61.2% | +7.91 | +0.161 | +3.77 / -6.05 | 2 |
| pct_scalp | 76 | 27.6% | n/a | -22.92 | -0.302 | +1.42 / -0.96 | 9 |
| scalp | 69 | 26.1% | n/a | -25.64 | -0.372 | +0.84 / -0.80 | 10 |
| ALL | 590 | 49.8% | n/a | -127.33 | -0.216 | +2.87 / -3.28 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
