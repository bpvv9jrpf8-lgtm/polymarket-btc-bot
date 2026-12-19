# BTC 1h paper trading report

Updated: 2026-12-19 02:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 266 | 51.9% | 51.8% | -7.62 | -0.029 | +3.29 / -3.61 | 5 |
| fair_03 | 291 | 46.4% | 46.0% | -2.79 | -0.010 | +4.74 / -4.12 | 14 |
| fair_10 | 253 | 39.5% | 44.3% | -130.36 | -0.515 | +4.37 / -3.71 | 12 |
| fair_fav | 273 | 63.4% | 63.0% | -1.35 | -0.005 | +3.50 / -6.08 | 8 |
| late_favorite | 140 | 87.1% | 86.1% | +11.06 | +0.079 | +1.34 / -8.44 | 2 |
| maker_fav | 190 | 83.2% | 85.0% | -34.60 | -0.182 | +1.48 / -8.40 | 3 |
| momentum | 187 | 55.6% | 61.2% | -113.41 | -0.606 | +3.76 / -6.08 | 6 |
| pct_scalp | 262 | 27.9% | n/a | -83.06 | -0.317 | +1.36 / -0.96 | 21 |
| scalp | 229 | 31.9% | n/a | -65.42 | -0.286 | +0.71 / -0.75 | 12 |
| ALL | 2093 | 51.5% | n/a | -420.24 | -0.201 | +2.86 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
