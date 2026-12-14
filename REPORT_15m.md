# BTC 15m paper trading report

Updated: 2026-12-14 11:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 741 | 48.7% | 49.6% | -93.01 | -0.126 | +3.31 / -3.39 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 825 | 49.3% | 49.6% | -58.02 | -0.070 | +4.15 / -4.18 | 12 |
| fair_10 | 725 | 48.6% | 45.5% | +193.14 | +0.266 | +4.52 / -3.75 | 13 |
| fair_fav | 751 | 68.0% | 65.2% | +181.72 | +0.242 | +3.27 / -6.20 | 4 |
| late_favorite | 324 | 88.6% | 87.2% | +38.35 | +0.118 | +1.25 / -8.62 | 2 |
| maker_fav | 376 | 81.6% | 86.3% | -175.50 | -0.467 | +1.35 / -8.53 | 2 |
| momentum | 457 | 66.3% | 62.3% | +159.28 | +0.349 | +3.66 / -6.16 | 4 |
| pct_scalp | 697 | 39.0% | n/a | -133.88 | -0.192 | +1.57 / -1.32 | 11 |
| scalp | 302 | 40.1% | n/a | -86.99 | -0.288 | +0.95 / -1.11 | 15 |
| ALL | 5209 | 56.2% | n/a | +30.86 | +0.006 | +2.94 / -3.75 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
