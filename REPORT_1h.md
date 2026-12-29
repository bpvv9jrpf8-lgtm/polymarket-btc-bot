# BTC 1h paper trading report

Updated: 2026-12-29 22:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 465 | 51.4% | 50.5% | +23.97 | +0.052 | +3.27 / -3.36 | 9 |
| fair_03 | 499 | 44.7% | 45.8% | -78.12 | -0.157 | +4.69 / -4.07 | 15 |
| fair_10 | 433 | 45.3% | 44.9% | -0.87 | -0.002 | +4.33 / -3.59 | 12 |
| fair_fav | 469 | 62.9% | 63.0% | -27.59 | -0.059 | +3.47 / -6.04 | 8 |
| late_favorite | 249 | 87.6% | 86.0% | +31.56 | +0.127 | +1.33 / -8.35 | 2 |
| maker_fav | 333 | 84.1% | 85.0% | -30.30 | -0.091 | +1.49 / -8.43 | 3 |
| momentum | 318 | 59.7% | 61.7% | -78.02 | -0.245 | +3.73 / -6.14 | 7 |
| pct_scalp | 447 | 29.1% | n/a | -134.68 | -0.301 | +1.35 / -0.98 | 25 |
| scalp | 394 | 32.7% | n/a | -101.21 | -0.257 | +0.72 / -0.73 | 12 |
| ALL | 3615 | 52.8% | n/a | -373.44 | -0.103 | +2.84 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
