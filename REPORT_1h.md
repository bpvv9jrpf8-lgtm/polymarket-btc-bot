# BTC 1h paper trading report

Updated: 2026-12-23 16:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 100.0% | 59.4% | +20.05 | +4.011 | +4.01 / +0.00 | 0 |
| control_random | 350 | 52.6% | 51.6% | +21.89 | +0.063 | +3.29 / -3.52 | 6 |
| fair_03 | 381 | 44.6% | 45.7% | -58.72 | -0.154 | +4.73 / -4.09 | 14 |
| fair_10 | 327 | 41.3% | 44.5% | -117.42 | -0.359 | +4.38 / -3.69 | 12 |
| fair_fav | 357 | 61.3% | 63.1% | -78.08 | -0.219 | +3.46 / -6.05 | 8 |
| late_favorite | 180 | 87.2% | 86.3% | +12.33 | +0.069 | +1.31 / -8.38 | 2 |
| maker_fav | 250 | 84.0% | 85.1% | -27.10 | -0.108 | +1.48 / -8.42 | 3 |
| momentum | 239 | 55.6% | 61.4% | -149.02 | -0.624 | +3.75 / -6.11 | 7 |
| pct_scalp | 340 | 30.0% | n/a | -91.02 | -0.268 | +1.36 / -0.96 | 21 |
| scalp | 296 | 32.8% | n/a | -78.46 | -0.265 | +0.72 / -0.75 | 12 |
| ALL | 2725 | 51.8% | n/a | -545.55 | -0.200 | +2.83 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
