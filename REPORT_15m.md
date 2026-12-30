# BTC 15m paper trading report

Updated: 2026-12-30 03:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 55.9% | 57.9% | -8.40 | -0.247 | +4.03 / -5.67 | 4 |
| control_random | 1774 | 49.0% | 49.3% | -114.26 | -0.064 | +3.36 / -3.35 | 12 |
| fade | 10 | 20.0% | 22.9% | -3.27 | -0.327 | +7.51 / -2.29 | 5 |
| fair_03 | 1943 | 50.5% | 49.4% | +131.60 | +0.068 | +4.20 / -4.14 | 12 |
| fair_10 | 1694 | 49.9% | 45.1% | +737.58 | +0.435 | +4.62 / -3.73 | 13 |
| fair_fav | 1782 | 68.0% | 64.8% | +483.41 | +0.271 | +3.29 / -6.14 | 5 |
| late_favorite | 806 | 86.0% | 87.0% | -98.36 | -0.122 | +1.27 / -8.63 | 3 |
| maker_fav | 917 | 80.8% | 86.3% | -501.50 | -0.547 | +1.36 / -8.57 | 3 |
| momentum | 1005 | 66.5% | 62.4% | +365.05 | +0.363 | +3.68 / -6.20 | 4 |
| pct_scalp | 1630 | 37.3% | n/a | -386.29 | -0.237 | +1.55 / -1.30 | 14 |
| scalp | 678 | 45.6% | n/a | -64.52 | -0.095 | +1.07 / -1.07 | 15 |
| ALL | 12273 | 56.6% | n/a | +541.05 | +0.044 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
