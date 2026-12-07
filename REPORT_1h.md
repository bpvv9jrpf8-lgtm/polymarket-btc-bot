# BTC 1h paper trading report

Updated: 2026-12-07 03:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 63 | 50.8% | 54.3% | -24.76 | -0.393 | +3.33 / -4.23 | 4 |
| fair_03 | 68 | 45.6% | 42.4% | +18.31 | +0.269 | +5.11 / -3.79 | 5 |
| fair_10 | 61 | 37.7% | 43.6% | -38.71 | -0.635 | +4.23 / -3.58 | 7 |
| fair_fav | 64 | 70.3% | 62.8% | +44.85 | +0.701 | +3.61 / -6.20 | 3 |
| late_favorite | 30 | 83.3% | 86.1% | -9.14 | -0.305 | +1.33 / -8.47 | 2 |
| maker_fav | 42 | 81.0% | 85.5% | -19.20 | -0.457 | +1.43 / -8.46 | 2 |
| momentum | 40 | 60.0% | 61.4% | -7.75 | -0.194 | +3.75 / -6.11 | 2 |
| pct_scalp | 64 | 28.1% | n/a | -18.49 | -0.289 | +1.42 / -0.96 | 9 |
| scalp | 58 | 27.6% | n/a | -21.97 | -0.379 | +0.83 / -0.84 | 7 |
| ALL | 490 | 50.6% | n/a | -76.85 | -0.157 | +2.97 / -3.36 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
