# BTC 1h paper trading report

Updated: 2026-12-27 06:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 418 | 50.7% | 50.7% | -15.87 | -0.038 | +3.29 / -3.46 | 9 |
| fair_03 | 451 | 44.1% | 45.5% | -84.38 | -0.187 | +4.69 / -4.04 | 15 |
| fair_10 | 390 | 44.1% | 44.6% | -37.11 | -0.095 | +4.34 / -3.59 | 12 |
| fair_fav | 424 | 62.3% | 63.1% | -56.65 | -0.134 | +3.44 / -6.04 | 8 |
| late_favorite | 226 | 87.2% | 86.2% | +16.29 | +0.072 | +1.32 / -8.37 | 2 |
| maker_fav | 298 | 83.6% | 85.0% | -42.50 | -0.143 | +1.49 / -8.42 | 3 |
| momentum | 284 | 57.4% | 61.5% | -130.10 | -0.458 | +3.75 / -6.12 | 7 |
| pct_scalp | 402 | 30.6% | n/a | -104.99 | -0.261 | +1.35 / -0.97 | 21 |
| scalp | 353 | 32.3% | n/a | -94.03 | -0.266 | +0.72 / -0.74 | 12 |
| ALL | 3253 | 52.2% | n/a | -531.40 | -0.163 | +2.82 / -3.43 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
