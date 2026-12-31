# BTC 15m paper trading report

Updated: 2026-12-31 20:16 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 36 | 58.3% | 57.6% | +0.70 | +0.019 | +4.08 / -5.67 | 4 |
| control_random | 1904 | 49.3% | 49.6% | -123.27 | -0.065 | +3.32 / -3.36 | 12 |
| fade | 12 | 25.0% | 23.1% | +1.86 | +0.155 | +7.46 / -2.28 | 5 |
| fair_03 | 2091 | 50.5% | 49.2% | +190.79 | +0.091 | +4.21 / -4.12 | 12 |
| fair_10 | 1816 | 49.8% | 44.9% | +824.47 | +0.454 | +4.64 / -3.70 | 13 |
| fair_fav | 1915 | 68.2% | 64.7% | +575.45 | +0.300 | +3.30 / -6.13 | 5 |
| late_favorite | 866 | 86.5% | 87.0% | -63.73 | -0.074 | +1.26 / -8.64 | 3 |
| maker_fav | 993 | 81.5% | 86.3% | -478.80 | -0.482 | +1.36 / -8.57 | 3 |
| momentum | 1070 | 66.3% | 62.2% | +382.09 | +0.357 | +3.69 / -6.19 | 4 |
| pct_scalp | 1752 | 37.7% | n/a | -396.89 | -0.227 | +1.55 / -1.30 | 14 |
| scalp | 725 | 45.9% | n/a | -62.50 | -0.086 | +1.07 / -1.07 | 15 |
| ALL | 13180 | 56.8% | n/a | +850.17 | +0.065 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
