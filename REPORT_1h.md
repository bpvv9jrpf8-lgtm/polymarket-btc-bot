# BTC 1h paper trading report

Updated: 2026-12-12 08:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 157 | 50.3% | 52.5% | -40.96 | -0.261 | +3.33 / -3.90 | 5 |
| fair_03 | 170 | 47.1% | 46.7% | -2.41 | -0.014 | +4.75 / -4.25 | 14 |
| fair_10 | 148 | 39.9% | 47.0% | -112.68 | -0.761 | +4.33 / -4.13 | 12 |
| fair_fav | 164 | 63.4% | 63.0% | -1.34 | -0.008 | +3.55 / -6.17 | 8 |
| late_favorite | 86 | 84.9% | 86.1% | -12.61 | -0.147 | +1.33 / -8.45 | 2 |
| maker_fav | 113 | 80.5% | 85.0% | -50.30 | -0.445 | +1.48 / -8.42 | 3 |
| momentum | 112 | 52.7% | 61.0% | -98.47 | -0.879 | +3.83 / -6.13 | 6 |
| pct_scalp | 156 | 23.7% | n/a | -64.04 | -0.410 | +1.38 / -0.97 | 21 |
| scalp | 141 | 29.1% | n/a | -41.89 | -0.297 | +0.76 / -0.73 | 10 |
| ALL | 1248 | 50.0% | n/a | -420.95 | -0.337 | +2.90 / -3.58 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
