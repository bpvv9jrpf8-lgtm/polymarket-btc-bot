# BTC 15m paper trading report

Updated: 2026-12-30 21:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 55.9% | 57.9% | -8.40 | -0.247 | +4.03 / -5.67 | 4 |
| control_random | 1832 | 49.1% | 49.3% | -109.54 | -0.060 | +3.35 / -3.35 | 12 |
| fade | 11 | 27.3% | 23.2% | +4.09 | +0.372 | +7.46 / -2.29 | 5 |
| fair_03 | 2006 | 50.4% | 49.3% | +145.00 | +0.072 | +4.21 / -4.14 | 12 |
| fair_10 | 1748 | 49.9% | 45.0% | +783.89 | +0.448 | +4.62 / -3.72 | 13 |
| fair_fav | 1840 | 67.9% | 64.8% | +495.79 | +0.269 | +3.30 / -6.14 | 5 |
| late_favorite | 835 | 86.1% | 87.0% | -93.60 | -0.112 | +1.26 / -8.64 | 3 |
| maker_fav | 949 | 81.1% | 86.3% | -487.70 | -0.514 | +1.36 / -8.57 | 3 |
| momentum | 1033 | 66.2% | 62.3% | +353.99 | +0.343 | +3.68 / -6.19 | 4 |
| pct_scalp | 1684 | 37.5% | n/a | -395.28 | -0.235 | +1.54 / -1.30 | 14 |
| scalp | 698 | 46.1% | n/a | -57.98 | -0.083 | +1.07 / -1.07 | 15 |
| ALL | 12670 | 56.7% | n/a | +630.26 | +0.050 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
