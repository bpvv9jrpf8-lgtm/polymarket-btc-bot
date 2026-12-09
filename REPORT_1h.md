# BTC 1h paper trading report

Updated: 2026-12-09 06:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 102 | 54.9% | 53.9% | +6.00 | +0.059 | +3.44 / -4.06 | 4 |
| fair_03 | 110 | 44.5% | 44.2% | -1.65 | -0.015 | +5.08 / -4.11 | 14 |
| fair_10 | 97 | 37.1% | 44.6% | -76.72 | -0.791 | +4.51 / -3.92 | 12 |
| fair_fav | 106 | 63.2% | 62.5% | +3.10 | +0.029 | +3.59 / -6.08 | 8 |
| late_favorite | 57 | 84.2% | 86.1% | -12.10 | -0.212 | +1.33 / -8.45 | 2 |
| maker_fav | 73 | 80.8% | 85.0% | -30.50 | -0.418 | +1.49 / -8.46 | 3 |
| momentum | 70 | 55.7% | 60.4% | -36.24 | -0.518 | +3.91 / -6.09 | 4 |
| pct_scalp | 103 | 23.3% | n/a | -42.88 | -0.416 | +1.41 / -0.97 | 21 |
| scalp | 94 | 27.7% | n/a | -31.36 | -0.334 | +0.79 / -0.76 | 10 |
| ALL | 812 | 49.8% | n/a | -222.35 | -0.274 | +2.98 / -3.49 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
