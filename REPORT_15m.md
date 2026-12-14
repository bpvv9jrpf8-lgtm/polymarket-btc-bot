# BTC 15m paper trading report

Updated: 2026-12-14 05:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 724 | 48.6% | 49.5% | -87.10 | -0.120 | +3.32 / -3.38 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 803 | 49.4% | 49.5% | -40.11 | -0.050 | +4.17 / -4.17 | 12 |
| fair_10 | 708 | 48.4% | 45.4% | +186.81 | +0.264 | +4.53 / -3.75 | 13 |
| fair_fav | 730 | 68.1% | 65.3% | +173.80 | +0.238 | +3.26 / -6.21 | 4 |
| late_favorite | 318 | 88.4% | 87.2% | +29.51 | +0.093 | +1.24 / -8.62 | 2 |
| maker_fav | 365 | 81.6% | 86.3% | -169.80 | -0.465 | +1.35 / -8.53 | 2 |
| momentum | 447 | 66.2% | 62.3% | +154.85 | +0.346 | +3.67 / -6.16 | 4 |
| pct_scalp | 679 | 39.0% | n/a | -129.68 | -0.191 | +1.57 / -1.32 | 11 |
| scalp | 297 | 39.4% | n/a | -90.31 | -0.304 | +0.95 / -1.12 | 15 |
| ALL | 5082 | 56.1% | n/a | +33.75 | +0.007 | +2.94 / -3.75 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
