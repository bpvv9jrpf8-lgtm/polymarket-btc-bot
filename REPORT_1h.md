# BTC 1h paper trading report

Updated: 2026-12-29 10:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 455 | 51.6% | 50.8% | +22.93 | +0.050 | +3.29 / -3.41 | 9 |
| fair_03 | 489 | 44.4% | 45.8% | -92.65 | -0.189 | +4.69 / -4.09 | 15 |
| fair_10 | 425 | 45.2% | 44.8% | -1.22 | -0.003 | +4.34 / -3.58 | 12 |
| fair_fav | 460 | 62.2% | 63.0% | -59.77 | -0.130 | +3.47 / -6.04 | 8 |
| late_favorite | 242 | 87.6% | 86.0% | +32.43 | +0.134 | +1.34 / -8.36 | 2 |
| maker_fav | 323 | 83.9% | 85.0% | -35.00 | -0.108 | +1.49 / -8.42 | 3 |
| momentum | 311 | 59.2% | 61.6% | -91.10 | -0.293 | +3.74 / -6.13 | 7 |
| pct_scalp | 437 | 28.8% | n/a | -132.57 | -0.303 | +1.35 / -0.97 | 25 |
| scalp | 385 | 33.2% | n/a | -96.56 | -0.251 | +0.73 / -0.74 | 12 |
| ALL | 3535 | 52.6% | n/a | -431.69 | -0.122 | +2.84 / -3.41 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
