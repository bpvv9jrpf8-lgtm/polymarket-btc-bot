# BTC 1h paper trading report

Updated: 2026-12-21 23:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 318 | 53.8% | 52.2% | +37.47 | +0.118 | +3.27 / -3.55 | 5 |
| fair_03 | 347 | 45.2% | 45.9% | -38.70 | -0.112 | +4.71 / -4.09 | 14 |
| fair_10 | 299 | 40.8% | 44.8% | -130.77 | -0.437 | +4.31 / -3.71 | 12 |
| fair_fav | 325 | 62.5% | 63.1% | -36.41 | -0.112 | +3.46 / -6.05 | 8 |
| late_favorite | 162 | 87.7% | 86.2% | +20.33 | +0.126 | +1.33 / -8.43 | 2 |
| maker_fav | 227 | 83.7% | 85.1% | -30.80 | -0.136 | +1.47 / -8.39 | 3 |
| momentum | 222 | 55.9% | 61.5% | -135.19 | -0.609 | +3.74 / -6.11 | 7 |
| pct_scalp | 310 | 29.0% | n/a | -90.52 | -0.292 | +1.35 / -0.96 | 21 |
| scalp | 271 | 31.0% | n/a | -78.96 | -0.291 | +0.72 / -0.75 | 12 |
| ALL | 2485 | 51.8% | n/a | -467.35 | -0.188 | +2.84 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
