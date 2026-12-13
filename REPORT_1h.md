# BTC 1h paper trading report

Updated: 2026-12-13 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 179 | 50.8% | 53.4% | -52.48 | -0.293 | +3.18 / -3.88 | 5 |
| fair_03 | 197 | 46.7% | 46.7% | -8.40 | -0.043 | +4.70 / -4.20 | 14 |
| fair_10 | 174 | 39.1% | 46.3% | -132.89 | -0.764 | +4.26 / -3.98 | 12 |
| fair_fav | 188 | 63.3% | 63.1% | -4.24 | -0.023 | +3.53 / -6.14 | 8 |
| late_favorite | 99 | 86.9% | 86.0% | +6.06 | +0.061 | +1.35 / -8.45 | 2 |
| maker_fav | 127 | 81.1% | 85.0% | -49.60 | -0.391 | +1.48 / -8.42 | 3 |
| momentum | 128 | 55.5% | 61.2% | -79.35 | -0.620 | +3.79 / -6.11 | 6 |
| pct_scalp | 178 | 25.3% | n/a | -69.47 | -0.390 | +1.35 / -0.98 | 21 |
| scalp | 159 | 27.7% | n/a | -51.60 | -0.325 | +0.75 / -0.73 | 12 |
| ALL | 1430 | 50.3% | n/a | -438.23 | -0.306 | +2.87 / -3.53 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
