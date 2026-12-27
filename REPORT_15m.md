# BTC 15m paper trading report

Updated: 2026-12-27 00:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 29 | 58.6% | 58.6% | -1.44 | -0.050 | +4.00 / -5.79 | 3 |
| control_random | 1530 | 49.1% | 49.1% | -63.26 | -0.041 | +3.40 / -3.36 | 12 |
| fade | 7 | 14.3% | 23.3% | -6.56 | -0.937 | +7.46 / -2.34 | 5 |
| fair_03 | 1684 | 49.5% | 49.3% | -45.55 | -0.027 | +4.19 / -4.16 | 12 |
| fair_10 | 1466 | 48.7% | 44.8% | +504.43 | +0.344 | +4.64 / -3.74 | 13 |
| fair_fav | 1540 | 67.8% | 64.9% | +375.48 | +0.244 | +3.28 / -6.15 | 4 |
| late_favorite | 688 | 86.2% | 87.0% | -68.23 | -0.099 | +1.27 / -8.63 | 3 |
| maker_fav | 786 | 80.5% | 86.3% | -455.20 | -0.579 | +1.35 / -8.57 | 3 |
| momentum | 889 | 65.6% | 62.3% | +251.19 | +0.283 | +3.68 / -6.20 | 4 |
| pct_scalp | 1420 | 38.2% | n/a | -286.46 | -0.202 | +1.55 / -1.29 | 11 |
| scalp | 600 | 44.0% | n/a | -88.97 | -0.148 | +1.04 / -1.08 | 15 |
| ALL | 10639 | 56.2% | n/a | +115.43 | +0.011 | +2.97 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
