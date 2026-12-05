# BTC 1h paper trading report

Updated: 2026-12-05 17:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 38 | 50.0% | 52.3% | -10.23 | -0.269 | +3.66 / -4.20 | 3 |
| fair_03 | 42 | 47.6% | 40.1% | +29.86 | +0.711 | +5.53 / -3.67 | 5 |
| fair_10 | 37 | 37.8% | 46.7% | -34.36 | -0.929 | +4.07 / -3.97 | 7 |
| fair_fav | 40 | 62.5% | 64.7% | -10.51 | -0.263 | +3.47 / -6.49 | 3 |
| late_favorite | 22 | 77.3% | 86.0% | -19.64 | -0.893 | +1.33 / -8.47 | 2 |
| maker_fav | 28 | 75.0% | 85.6% | -29.60 | -1.057 | +1.42 / -8.50 | 2 |
| momentum | 24 | 58.3% | 61.7% | -9.16 | -0.382 | +3.65 / -6.02 | 2 |
| pct_scalp | 40 | 30.0% | n/a | -9.65 | -0.241 | +1.45 / -0.97 | 9 |
| scalp | 34 | 17.6% | n/a | -17.05 | -0.501 | +1.05 / -0.83 | 7 |
| ALL | 305 | 48.5% | n/a | -110.34 | -0.362 | +3.05 / -3.58 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
