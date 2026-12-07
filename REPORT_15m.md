# BTC 15m paper trading report

Updated: 2026-12-07 20:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 75.0% | 58.8% | +6.30 | +1.575 | +4.02 / -5.75 | 1 |
| control_random | 319 | 52.4% | 51.4% | +18.68 | +0.059 | +3.24 / -3.44 | 12 |
| fair_03 | 359 | 46.2% | 46.4% | -19.52 | -0.054 | +4.38 / -3.87 | 11 |
| fair_10 | 312 | 45.5% | 42.7% | +74.87 | +0.240 | +4.75 / -3.53 | 12 |
| fair_fav | 313 | 65.8% | 65.7% | -10.72 | -0.034 | +3.17 / -6.20 | 4 |
| late_favorite | 128 | 88.3% | 87.1% | +12.63 | +0.099 | +1.25 / -8.57 | 1 |
| maker_fav | 151 | 80.8% | 86.3% | -83.60 | -0.554 | +1.34 / -8.54 | 2 |
| momentum | 209 | 62.2% | 61.6% | +2.15 | +0.010 | +3.72 / -6.09 | 4 |
| pct_scalp | 293 | 42.0% | n/a | -31.67 | -0.108 | +1.59 / -1.34 | 11 |
| scalp | 127 | 43.3% | n/a | -32.90 | -0.259 | +0.88 / -1.13 | 10 |
| ALL | 2215 | 55.4% | n/a | -63.77 | -0.029 | +2.97 / -3.75 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
