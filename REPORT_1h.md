# BTC 1h paper trading report

Updated: 2026-12-31 20:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 77.8% | 58.2% | +17.15 | +1.906 | +3.91 / -5.10 | 1 |
| control_random | 499 | 51.1% | 50.6% | +8.71 | +0.017 | +3.26 / -3.37 | 9 |
| fair_03 | 536 | 45.5% | 46.0% | -47.87 | -0.089 | +4.66 / -4.06 | 15 |
| fair_10 | 468 | 45.5% | 44.6% | +21.78 | +0.047 | +4.33 / -3.53 | 12 |
| fair_fav | 503 | 62.8% | 63.0% | -32.67 | -0.065 | +3.47 / -6.04 | 8 |
| late_favorite | 271 | 87.5% | 86.0% | +33.10 | +0.122 | +1.34 / -8.38 | 2 |
| maker_fav | 357 | 83.5% | 85.0% | -53.60 | -0.150 | +1.49 / -8.43 | 3 |
| momentum | 340 | 59.7% | 61.8% | -88.46 | -0.260 | +3.71 / -6.14 | 7 |
| pct_scalp | 480 | 28.7% | n/a | -149.28 | -0.311 | +1.35 / -0.98 | 25 |
| scalp | 425 | 33.4% | n/a | -105.11 | -0.247 | +0.73 / -0.74 | 12 |
| ALL | 3888 | 52.8% | n/a | -396.26 | -0.102 | +2.83 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
