# BTC 1h paper trading report

Updated: 2026-12-25 08:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 381 | 52.5% | 51.5% | +23.86 | +0.063 | +3.27 / -3.48 | 6 |
| fair_03 | 414 | 43.2% | 45.6% | -116.79 | -0.282 | +4.68 / -4.06 | 15 |
| fair_10 | 355 | 40.6% | 43.7% | -126.80 | -0.357 | +4.41 / -3.61 | 12 |
| fair_fav | 388 | 61.9% | 63.2% | -68.78 | -0.177 | +3.43 / -6.03 | 8 |
| late_favorite | 200 | 87.0% | 86.3% | +8.36 | +0.042 | +1.30 / -8.41 | 2 |
| maker_fav | 272 | 83.1% | 85.1% | -53.60 | -0.197 | +1.48 / -8.42 | 3 |
| momentum | 260 | 55.8% | 61.4% | -158.44 | -0.609 | +3.75 / -6.11 | 7 |
| pct_scalp | 367 | 30.0% | n/a | -100.29 | -0.273 | +1.36 / -0.97 | 21 |
| scalp | 323 | 32.8% | n/a | -85.58 | -0.265 | +0.72 / -0.74 | 12 |
| ALL | 2967 | 51.6% | n/a | -660.11 | -0.222 | +2.81 / -3.45 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
