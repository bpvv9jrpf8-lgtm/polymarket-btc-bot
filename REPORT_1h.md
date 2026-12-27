# BTC 1h paper trading report

Updated: 2026-12-27 18:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 428 | 50.7% | 50.8% | -18.97 | -0.044 | +3.26 / -3.45 | 9 |
| fair_03 | 461 | 44.3% | 45.5% | -76.54 | -0.166 | +4.72 / -4.04 | 15 |
| fair_10 | 399 | 44.1% | 44.7% | -38.88 | -0.097 | +4.32 / -3.58 | 12 |
| fair_fav | 433 | 62.1% | 63.1% | -63.08 | -0.146 | +3.45 / -6.05 | 8 |
| late_favorite | 231 | 87.4% | 86.2% | +24.25 | +0.105 | +1.32 / -8.37 | 2 |
| maker_fav | 306 | 84.0% | 85.0% | -31.10 | -0.102 | +1.48 / -8.42 | 3 |
| momentum | 290 | 57.2% | 61.6% | -139.38 | -0.481 | +3.75 / -6.14 | 7 |
| pct_scalp | 410 | 30.0% | n/a | -112.59 | -0.275 | +1.35 / -0.97 | 21 |
| scalp | 360 | 32.2% | n/a | -96.71 | -0.269 | +0.72 / -0.74 | 12 |
| ALL | 3325 | 52.2% | n/a | -535.06 | -0.161 | +2.82 / -3.42 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
