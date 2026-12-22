# BTC 15m paper trading report

Updated: 2026-12-22 05:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 22 | 59.1% | 59.0% | -0.99 | -0.045 | +3.91 / -5.76 | 3 |
| control_random | 1233 | 49.2% | 49.4% | -61.66 | -0.050 | +3.37 / -3.37 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1357 | 50.2% | 49.4% | +41.95 | +0.031 | +4.17 / -4.14 | 12 |
| fair_10 | 1174 | 48.6% | 45.1% | +357.12 | +0.304 | +4.60 / -3.75 | 13 |
| fair_fav | 1243 | 67.9% | 65.1% | +294.89 | +0.237 | +3.26 / -6.16 | 4 |
| late_favorite | 557 | 85.5% | 87.1% | -101.89 | -0.183 | +1.26 / -8.65 | 3 |
| maker_fav | 631 | 79.9% | 86.4% | -410.80 | -0.651 | +1.35 / -8.57 | 3 |
| momentum | 731 | 65.8% | 62.3% | +217.50 | +0.298 | +3.67 / -6.18 | 4 |
| pct_scalp | 1142 | 38.3% | n/a | -228.38 | -0.200 | +1.54 / -1.28 | 11 |
| scalp | 493 | 41.4% | n/a | -115.20 | -0.234 | +0.98 / -1.09 | 15 |
| ALL | 8587 | 56.1% | n/a | -16.49 | -0.002 | +2.95 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
