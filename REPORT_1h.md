# BTC 1h paper trading report

Updated: 2027-01-02 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 14 | 78.6% | 57.1% | +29.40 | +2.100 | +4.18 / -5.52 | 1 |
| control_random | 534 | 51.3% | 50.4% | +29.23 | +0.055 | +3.25 / -3.31 | 9 |
| fair_03 | 573 | 45.7% | 45.8% | -30.88 | -0.054 | +4.64 / -4.01 | 15 |
| fair_10 | 496 | 45.2% | 44.4% | +16.22 | +0.033 | +4.34 / -3.52 | 12 |
| fair_fav | 536 | 63.2% | 63.2% | -20.25 | -0.038 | +3.45 / -6.04 | 8 |
| late_favorite | 289 | 87.5% | 86.0% | +36.57 | +0.127 | +1.34 / -8.40 | 2 |
| maker_fav | 377 | 83.6% | 85.0% | -52.90 | -0.140 | +1.49 / -8.42 | 3 |
| momentum | 360 | 59.7% | 61.9% | -97.21 | -0.270 | +3.71 / -6.17 | 7 |
| pct_scalp | 509 | 29.5% | n/a | -149.47 | -0.294 | +1.35 / -0.98 | 25 |
| scalp | 450 | 34.0% | n/a | -107.12 | -0.238 | +0.73 / -0.73 | 12 |
| ALL | 4138 | 53.1% | n/a | -346.42 | -0.084 | +2.83 / -3.38 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
