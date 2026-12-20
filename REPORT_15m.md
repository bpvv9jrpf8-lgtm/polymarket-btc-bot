# BTC 15m paper trading report

Updated: 2026-12-20 19:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 20 | 55.0% | 58.8% | -8.49 | -0.425 | +3.94 / -5.76 | 3 |
| control_random | 1150 | 49.0% | 49.5% | -107.07 | -0.093 | +3.34 / -3.39 | 12 |
| fade | 3 | 0.0% | 22.7% | -6.91 | -2.303 | +0.00 / -2.30 | 3 |
| fair_03 | 1269 | 50.2% | 49.4% | +51.36 | +0.040 | +4.18 / -4.13 | 12 |
| fair_10 | 1100 | 49.0% | 45.2% | +369.85 | +0.336 | +4.59 / -3.75 | 13 |
| fair_fav | 1161 | 67.9% | 65.0% | +279.00 | +0.240 | +3.28 / -6.17 | 4 |
| late_favorite | 513 | 86.0% | 87.0% | -63.25 | -0.123 | +1.26 / -8.61 | 3 |
| maker_fav | 591 | 80.0% | 86.3% | -371.40 | -0.628 | +1.35 / -8.55 | 3 |
| momentum | 684 | 65.8% | 62.3% | +202.85 | +0.297 | +3.67 / -6.20 | 4 |
| pct_scalp | 1070 | 38.3% | n/a | -213.16 | -0.199 | +1.54 / -1.28 | 11 |
| scalp | 467 | 41.5% | n/a | -112.37 | -0.241 | +0.97 / -1.10 | 15 |
| ALL | 8028 | 56.1% | n/a | +20.41 | +0.003 | +2.95 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
