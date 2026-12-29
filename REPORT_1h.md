# BTC 1h paper trading report

Updated: 2026-12-29 16:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 460 | 51.5% | 50.6% | +23.91 | +0.052 | +3.30 / -3.40 | 9 |
| fair_03 | 494 | 44.5% | 45.8% | -87.09 | -0.176 | +4.68 / -4.08 | 15 |
| fair_10 | 429 | 45.2% | 44.9% | -2.28 | -0.005 | +4.33 / -3.59 | 12 |
| fair_fav | 465 | 62.6% | 63.0% | -40.51 | -0.087 | +3.47 / -6.04 | 8 |
| late_favorite | 247 | 87.4% | 86.0% | +29.40 | +0.119 | +1.33 / -8.35 | 2 |
| maker_fav | 328 | 83.8% | 85.0% | -37.70 | -0.115 | +1.49 / -8.43 | 3 |
| momentum | 315 | 59.7% | 61.7% | -77.38 | -0.246 | +3.73 / -6.13 | 7 |
| pct_scalp | 442 | 29.0% | n/a | -133.14 | -0.301 | +1.35 / -0.97 | 25 |
| scalp | 390 | 32.8% | n/a | -99.83 | -0.256 | +0.73 / -0.74 | 12 |
| ALL | 3578 | 52.7% | n/a | -402.81 | -0.113 | +2.84 / -3.40 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
