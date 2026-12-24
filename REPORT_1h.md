# BTC 1h paper trading report

Updated: 2026-12-24 20:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 371 | 52.8% | 51.5% | +36.17 | +0.097 | +3.29 / -3.48 | 6 |
| fair_03 | 404 | 43.6% | 45.5% | -97.15 | -0.240 | +4.70 / -4.06 | 14 |
| fair_10 | 346 | 40.8% | 44.2% | -132.79 | -0.384 | +4.37 / -3.65 | 12 |
| fair_fav | 379 | 61.7% | 63.2% | -70.87 | -0.187 | +3.43 / -6.03 | 8 |
| late_favorite | 193 | 87.6% | 86.4% | +18.14 | +0.094 | +1.30 / -8.40 | 2 |
| maker_fav | 265 | 83.8% | 85.1% | -34.50 | -0.130 | +1.47 / -8.41 | 3 |
| momentum | 252 | 55.6% | 61.3% | -158.06 | -0.627 | +3.76 / -6.11 | 7 |
| pct_scalp | 358 | 30.2% | n/a | -93.94 | -0.262 | +1.35 / -0.96 | 21 |
| scalp | 314 | 33.1% | n/a | -81.80 | -0.261 | +0.72 / -0.75 | 12 |
| ALL | 2889 | 51.8% | n/a | -596.84 | -0.207 | +2.81 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
