# BTC 15m paper trading report

Updated: 2026-12-08 13:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 80.0% | 60.0% | +9.75 | +1.951 | +3.88 / -5.75 | 1 |
| control_random | 360 | 51.7% | 51.7% | -14.71 | -0.041 | +3.19 / -3.49 | 12 |
| fair_03 | 403 | 46.7% | 47.7% | -58.74 | -0.146 | +4.28 / -4.01 | 11 |
| fair_10 | 351 | 45.6% | 43.5% | +56.52 | +0.161 | +4.67 / -3.61 | 12 |
| fair_fav | 356 | 66.0% | 65.9% | -10.19 | -0.029 | +3.17 / -6.23 | 4 |
| late_favorite | 152 | 88.8% | 87.0% | +23.47 | +0.154 | +1.25 / -8.53 | 1 |
| maker_fav | 171 | 80.1% | 86.3% | -105.60 | -0.618 | +1.35 / -8.54 | 2 |
| momentum | 237 | 63.3% | 61.7% | +25.81 | +0.109 | +3.71 / -6.10 | 4 |
| pct_scalp | 331 | 41.4% | n/a | -43.50 | -0.131 | +1.60 / -1.35 | 11 |
| scalp | 150 | 40.7% | n/a | -40.61 | -0.271 | +0.89 / -1.07 | 10 |
| ALL | 2516 | 55.4% | n/a | -157.80 | -0.063 | +2.93 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
