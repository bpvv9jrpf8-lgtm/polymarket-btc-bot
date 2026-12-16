# BTC 15m paper trading report

Updated: 2026-12-16 11:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 12 | 58.3% | 59.8% | -2.29 | -0.191 | +3.75 / -5.71 | 2 |
| control_random | 835 | 48.7% | 49.8% | -118.32 | -0.142 | +3.28 / -3.39 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 933 | 49.4% | 49.5% | -45.92 | -0.049 | +4.15 / -4.15 | 12 |
| fair_10 | 817 | 48.1% | 45.3% | +195.75 | +0.240 | +4.53 / -3.74 | 13 |
| fair_fav | 850 | 67.9% | 65.3% | +185.20 | +0.218 | +3.25 / -6.20 | 4 |
| late_favorite | 365 | 88.5% | 87.2% | +39.52 | +0.108 | +1.25 / -8.65 | 2 |
| maker_fav | 433 | 81.3% | 86.5% | -223.50 | -0.516 | +1.33 / -8.56 | 3 |
| momentum | 510 | 66.3% | 62.4% | +175.23 | +0.344 | +3.65 / -6.16 | 4 |
| pct_scalp | 786 | 40.1% | n/a | -127.68 | -0.162 | +1.56 / -1.31 | 11 |
| scalp | 347 | 41.2% | n/a | -98.42 | -0.284 | +0.95 / -1.15 | 15 |
| ALL | 5889 | 56.3% | n/a | -22.78 | -0.004 | +2.91 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
