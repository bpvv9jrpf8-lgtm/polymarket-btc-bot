# BTC 1h paper trading report

Updated: 2026-12-21 12:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 309 | 53.4% | 52.1% | +27.69 | +0.090 | +3.29 / -3.58 | 5 |
| fair_03 | 338 | 45.0% | 45.7% | -39.88 | -0.118 | +4.75 / -4.09 | 14 |
| fair_10 | 292 | 40.8% | 44.9% | -132.97 | -0.455 | +4.30 / -3.73 | 12 |
| fair_fav | 316 | 62.0% | 63.2% | -50.29 | -0.159 | +3.45 / -6.06 | 8 |
| late_favorite | 159 | 87.4% | 86.1% | +16.90 | +0.106 | +1.33 / -8.43 | 2 |
| maker_fav | 221 | 83.3% | 85.0% | -39.50 | -0.179 | +1.47 / -8.39 | 3 |
| momentum | 215 | 55.3% | 61.5% | -142.25 | -0.662 | +3.74 / -6.12 | 7 |
| pct_scalp | 302 | 29.1% | n/a | -88.36 | -0.293 | +1.34 / -0.97 | 21 |
| scalp | 262 | 31.3% | n/a | -75.01 | -0.286 | +0.73 / -0.75 | 12 |
| ALL | 2418 | 51.6% | n/a | -507.48 | -0.210 | +2.84 / -3.47 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
