# BTC 1h paper trading report

Updated: 2026-12-18 09:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 254 | 51.2% | 51.9% | -26.97 | -0.106 | +3.24 / -3.61 | 5 |
| fair_03 | 277 | 46.2% | 46.0% | -5.54 | -0.020 | +4.73 / -4.10 | 14 |
| fair_10 | 239 | 38.1% | 43.7% | -144.61 | -0.605 | +4.38 / -3.67 | 12 |
| fair_fav | 259 | 64.5% | 63.0% | +26.99 | +0.104 | +3.51 / -6.08 | 8 |
| late_favorite | 133 | 86.5% | 86.1% | +2.02 | +0.015 | +1.34 / -8.44 | 2 |
| maker_fav | 179 | 83.2% | 85.0% | -31.50 | -0.176 | +1.48 / -8.40 | 3 |
| momentum | 178 | 56.2% | 61.2% | -98.67 | -0.554 | +3.75 / -6.08 | 6 |
| pct_scalp | 248 | 26.6% | n/a | -85.88 | -0.346 | +1.35 / -0.96 | 21 |
| scalp | 218 | 31.7% | n/a | -59.22 | -0.272 | +0.72 / -0.73 | 12 |
| ALL | 1987 | 51.2% | n/a | -416.06 | -0.209 | +2.86 / -3.43 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
