# BTC 1h paper trading report

Updated: 2026-12-30 09:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 474 | 51.1% | 50.6% | +6.24 | +0.013 | +3.26 / -3.37 | 9 |
| fair_03 | 508 | 45.1% | 45.8% | -60.82 | -0.120 | +4.68 / -4.06 | 15 |
| fair_10 | 441 | 45.8% | 45.0% | +19.02 | +0.043 | +4.31 / -3.56 | 12 |
| fair_fav | 477 | 62.9% | 63.0% | -27.27 | -0.057 | +3.47 / -6.04 | 8 |
| late_favorite | 254 | 87.0% | 86.0% | +18.73 | +0.074 | +1.33 / -8.37 | 2 |
| maker_fav | 339 | 84.1% | 85.0% | -30.70 | -0.091 | +1.49 / -8.42 | 3 |
| momentum | 324 | 60.2% | 61.8% | -68.10 | -0.210 | +3.72 / -6.15 | 7 |
| pct_scalp | 455 | 29.0% | n/a | -138.98 | -0.305 | +1.35 / -0.98 | 25 |
| scalp | 402 | 32.6% | n/a | -103.38 | -0.257 | +0.73 / -0.73 | 12 |
| ALL | 3682 | 52.8% | n/a | -363.44 | -0.099 | +2.84 / -3.38 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
