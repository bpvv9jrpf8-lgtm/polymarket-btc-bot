# BTC 15m paper trading report

Updated: 2026-12-20 01:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 20 | 55.0% | 58.8% | -8.49 | -0.425 | +3.94 / -5.76 | 3 |
| control_random | 1091 | 48.5% | 49.3% | -128.36 | -0.118 | +3.35 / -3.39 | 12 |
| fade | 3 | 0.0% | 22.7% | -6.91 | -2.303 | +0.00 / -2.30 | 3 |
| fair_03 | 1203 | 50.3% | 49.3% | +64.14 | +0.053 | +4.19 / -4.13 | 12 |
| fair_10 | 1042 | 49.0% | 45.2% | +356.52 | +0.342 | +4.60 / -3.76 | 13 |
| fair_fav | 1098 | 68.0% | 65.0% | +278.19 | +0.253 | +3.28 / -6.18 | 4 |
| late_favorite | 477 | 86.0% | 87.0% | -60.79 | -0.127 | +1.26 / -8.62 | 3 |
| maker_fav | 561 | 80.0% | 86.3% | -353.50 | -0.630 | +1.35 / -8.55 | 3 |
| momentum | 650 | 65.8% | 62.4% | +193.00 | +0.297 | +3.67 / -6.20 | 4 |
| pct_scalp | 1016 | 38.6% | n/a | -196.59 | -0.193 | +1.54 / -1.28 | 11 |
| scalp | 444 | 40.8% | n/a | -118.26 | -0.266 | +0.96 / -1.11 | 15 |
| ALL | 7605 | 56.1% | n/a | +18.93 | +0.002 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
