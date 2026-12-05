# BTC 1h paper trading report

Updated: 2026-12-05 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 42 | 52.4% | 53.1% | -4.66 | -0.111 | +3.54 / -4.12 | 3 |
| fair_03 | 46 | 47.8% | 41.1% | +28.96 | +0.629 | +5.41 / -3.75 | 5 |
| fair_10 | 40 | 35.0% | 45.1% | -41.86 | -1.047 | +4.07 / -3.80 | 7 |
| fair_fav | 44 | 63.6% | 64.0% | -3.51 | -0.080 | +3.53 / -6.40 | 3 |
| late_favorite | 22 | 77.3% | 86.0% | -19.64 | -0.893 | +1.33 / -8.47 | 2 |
| maker_fav | 29 | 75.9% | 85.6% | -28.30 | -0.976 | +1.42 / -8.50 | 2 |
| momentum | 25 | 56.0% | 61.7% | -15.51 | -0.620 | +3.65 / -6.05 | 2 |
| pct_scalp | 44 | 29.5% | n/a | -11.35 | -0.258 | +1.43 / -0.96 | 9 |
| scalp | 38 | 23.7% | n/a | -15.52 | -0.408 | +0.92 / -0.82 | 7 |
| ALL | 330 | 48.8% | n/a | -111.40 | -0.338 | +3.01 / -3.53 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
