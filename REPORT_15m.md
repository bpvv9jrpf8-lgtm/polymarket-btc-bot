# BTC 15m paper trading report

Updated: 2026-12-19 14:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 19 | 52.6% | 58.7% | -12.44 | -0.655 | +3.94 / -5.76 | 3 |
| control_random | 1048 | 48.4% | 49.2% | -123.84 | -0.118 | +3.38 / -3.40 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1165 | 50.3% | 49.2% | +72.18 | +0.062 | +4.19 / -4.11 | 12 |
| fair_10 | 1008 | 49.2% | 45.1% | +372.73 | +0.370 | +4.60 / -3.73 | 13 |
| fair_fav | 1063 | 68.1% | 65.1% | +272.02 | +0.256 | +3.27 / -6.18 | 4 |
| late_favorite | 460 | 85.9% | 87.1% | -65.45 | -0.142 | +1.26 / -8.64 | 3 |
| maker_fav | 545 | 80.0% | 86.4% | -346.50 | -0.636 | +1.34 / -8.55 | 3 |
| momentum | 635 | 65.8% | 62.4% | +185.50 | +0.292 | +3.66 / -6.20 | 4 |
| pct_scalp | 977 | 38.7% | n/a | -186.97 | -0.191 | +1.55 / -1.29 | 11 |
| scalp | 435 | 41.1% | n/a | -113.38 | -0.261 | +0.96 / -1.11 | 15 |
| ALL | 7357 | 56.1% | n/a | +49.57 | +0.007 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
