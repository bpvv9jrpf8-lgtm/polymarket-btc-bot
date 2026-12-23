# BTC 1h paper trading report

Updated: 2026-12-23 21:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 100.0% | 59.4% | +20.05 | +4.011 | +4.01 / +0.00 | 0 |
| control_random | 353 | 52.7% | 51.6% | +27.17 | +0.077 | +3.30 / -3.51 | 6 |
| fair_03 | 385 | 44.9% | 45.9% | -53.12 | -0.138 | +4.71 / -4.10 | 14 |
| fair_10 | 330 | 40.9% | 44.3% | -125.62 | -0.381 | +4.38 / -3.68 | 12 |
| fair_fav | 361 | 61.5% | 63.1% | -72.77 | -0.202 | +3.46 / -6.05 | 8 |
| late_favorite | 182 | 87.4% | 86.3% | +15.57 | +0.086 | +1.31 / -8.38 | 2 |
| maker_fav | 253 | 84.2% | 85.1% | -22.10 | -0.087 | +1.48 / -8.42 | 3 |
| momentum | 240 | 55.4% | 61.4% | -154.17 | -0.642 | +3.75 / -6.10 | 7 |
| pct_scalp | 344 | 30.2% | n/a | -89.98 | -0.262 | +1.36 / -0.96 | 21 |
| scalp | 300 | 32.7% | n/a | -79.36 | -0.265 | +0.72 / -0.74 | 12 |
| ALL | 2753 | 51.9% | n/a | -534.32 | -0.194 | +2.83 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
