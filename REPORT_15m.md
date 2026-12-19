# BTC 15m paper trading report

Updated: 2026-12-19 08:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 19 | 52.6% | 58.7% | -12.44 | -0.655 | +3.94 / -5.76 | 3 |
| control_random | 1027 | 48.4% | 49.3% | -130.70 | -0.127 | +3.38 / -3.41 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1143 | 50.1% | 49.2% | +55.53 | +0.049 | +4.19 / -4.12 | 12 |
| fair_10 | 990 | 48.8% | 45.0% | +335.28 | +0.339 | +4.61 / -3.73 | 13 |
| fair_fav | 1043 | 68.2% | 65.1% | +269.33 | +0.258 | +3.27 / -6.19 | 4 |
| late_favorite | 452 | 86.1% | 87.1% | -55.37 | -0.122 | +1.26 / -8.64 | 3 |
| maker_fav | 531 | 79.8% | 86.4% | -345.70 | -0.651 | +1.34 / -8.55 | 3 |
| momentum | 624 | 66.0% | 62.4% | +193.94 | +0.311 | +3.66 / -6.20 | 4 |
| pct_scalp | 960 | 38.9% | n/a | -179.54 | -0.187 | +1.55 / -1.29 | 11 |
| scalp | 426 | 41.5% | n/a | -108.18 | -0.254 | +0.96 / -1.12 | 15 |
| ALL | 7217 | 56.1% | n/a | +17.88 | +0.002 | +2.96 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
