# BTC 15m paper trading report

Updated: 2026-12-14 00:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 705 | 48.7% | 49.5% | -86.31 | -0.122 | +3.33 / -3.40 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 781 | 50.1% | 49.5% | +7.59 | +0.010 | +4.19 / -4.18 | 12 |
| fair_10 | 687 | 49.5% | 45.8% | +223.49 | +0.325 | +4.52 / -3.78 | 12 |
| fair_fav | 712 | 68.1% | 65.2% | +177.36 | +0.249 | +3.27 / -6.21 | 4 |
| late_favorite | 311 | 88.7% | 87.2% | +39.68 | +0.128 | +1.24 / -8.61 | 2 |
| maker_fav | 354 | 81.6% | 86.3% | -163.80 | -0.463 | +1.35 / -8.53 | 2 |
| momentum | 437 | 66.4% | 62.3% | +156.34 | +0.358 | +3.67 / -6.17 | 4 |
| pct_scalp | 663 | 38.9% | n/a | -129.00 | -0.195 | +1.58 / -1.32 | 11 |
| scalp | 291 | 39.5% | n/a | -88.04 | -0.303 | +0.94 / -1.12 | 15 |
| ALL | 4952 | 56.4% | n/a | +143.10 | +0.029 | +2.95 / -3.75 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
