# BTC 1h paper trading report

Updated: 2027-01-01 19:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 81.8% | 57.2% | +26.55 | +2.414 | +4.08 / -5.10 | 1 |
| control_random | 516 | 51.2% | 50.6% | +11.82 | +0.023 | +3.24 / -3.34 | 9 |
| fair_03 | 554 | 46.0% | 45.9% | -19.86 | -0.036 | +4.65 / -4.03 | 15 |
| fair_10 | 482 | 45.4% | 44.6% | +18.78 | +0.039 | +4.31 / -3.52 | 12 |
| fair_fav | 519 | 63.0% | 63.0% | -26.11 | -0.050 | +3.47 / -6.04 | 8 |
| late_favorite | 278 | 87.8% | 86.0% | +42.63 | +0.153 | +1.34 / -8.38 | 2 |
| maker_fav | 366 | 83.6% | 85.0% | -50.20 | -0.137 | +1.49 / -8.43 | 3 |
| momentum | 349 | 59.9% | 61.9% | -85.79 | -0.246 | +3.71 / -6.15 | 7 |
| pct_scalp | 494 | 29.1% | n/a | -149.39 | -0.302 | +1.35 / -0.98 | 25 |
| scalp | 437 | 33.9% | n/a | -104.98 | -0.240 | +0.73 / -0.74 | 12 |
| ALL | 4006 | 53.0% | n/a | -336.55 | -0.084 | +2.83 / -3.38 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
