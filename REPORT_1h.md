# BTC 1h paper trading report

Updated: 2026-12-31 03:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 77.8% | 58.2% | +17.15 | +1.906 | +3.91 / -5.10 | 1 |
| control_random | 487 | 51.1% | 50.6% | +9.50 | +0.020 | +3.27 / -3.39 | 9 |
| fair_03 | 523 | 44.9% | 45.7% | -65.87 | -0.126 | +4.69 / -4.06 | 15 |
| fair_10 | 456 | 45.4% | 44.7% | +13.18 | +0.029 | +4.33 / -3.54 | 12 |
| fair_fav | 491 | 62.5% | 63.0% | -44.52 | -0.091 | +3.47 / -6.04 | 8 |
| late_favorite | 266 | 87.6% | 86.0% | +35.33 | +0.133 | +1.34 / -8.37 | 2 |
| maker_fav | 348 | 83.6% | 85.0% | -47.20 | -0.136 | +1.49 / -8.43 | 3 |
| momentum | 334 | 59.9% | 61.9% | -82.27 | -0.246 | +3.71 / -6.15 | 7 |
| pct_scalp | 468 | 28.4% | n/a | -148.38 | -0.317 | +1.35 / -0.98 | 25 |
| scalp | 415 | 33.3% | n/a | -103.86 | -0.250 | +0.73 / -0.74 | 12 |
| ALL | 3797 | 52.7% | n/a | -416.94 | -0.110 | +2.84 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
