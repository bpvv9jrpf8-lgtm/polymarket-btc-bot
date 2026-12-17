# BTC 15m paper trading report

Updated: 2026-12-17 04:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 13 | 61.5% | 60.2% | +1.16 | +0.089 | +3.71 / -5.71 | 2 |
| control_random | 898 | 48.4% | 49.7% | -142.07 | -0.158 | +3.29 / -3.40 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 998 | 49.8% | 49.3% | +10.52 | +0.011 | +4.19 / -4.13 | 12 |
| fair_10 | 872 | 48.3% | 45.0% | +244.99 | +0.281 | +4.56 / -3.71 | 13 |
| fair_fav | 908 | 68.2% | 65.1% | +241.17 | +0.266 | +3.28 / -6.19 | 4 |
| late_favorite | 388 | 87.9% | 87.1% | +20.56 | +0.053 | +1.25 / -8.64 | 2 |
| maker_fav | 465 | 81.1% | 86.4% | -248.50 | -0.534 | +1.34 / -8.56 | 3 |
| momentum | 547 | 66.2% | 62.4% | +178.26 | +0.326 | +3.65 / -6.18 | 4 |
| pct_scalp | 842 | 40.1% | n/a | -129.24 | -0.153 | +1.56 / -1.30 | 11 |
| scalp | 372 | 42.2% | n/a | -95.21 | -0.256 | +0.96 / -1.14 | 15 |
| ALL | 6305 | 56.4% | n/a | +77.38 | +0.012 | +2.93 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
