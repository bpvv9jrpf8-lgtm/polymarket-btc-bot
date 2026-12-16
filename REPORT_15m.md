# BTC 15m paper trading report

Updated: 2026-12-16 05:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 63.6% | 59.6% | +3.86 | +0.351 | +3.75 / -5.60 | 1 |
| control_random | 819 | 48.7% | 49.9% | -122.84 | -0.150 | +3.28 / -3.41 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 912 | 49.2% | 49.5% | -61.06 | -0.067 | +4.16 / -4.16 | 12 |
| fair_10 | 801 | 48.3% | 45.5% | +193.70 | +0.242 | +4.52 / -3.76 | 13 |
| fair_fav | 831 | 67.9% | 65.3% | +179.55 | +0.216 | +3.26 / -6.21 | 4 |
| late_favorite | 361 | 88.4% | 87.1% | +35.79 | +0.099 | +1.25 / -8.65 | 2 |
| maker_fav | 427 | 81.0% | 86.4% | -230.60 | -0.540 | +1.34 / -8.56 | 3 |
| momentum | 499 | 66.3% | 62.3% | +176.55 | +0.354 | +3.66 / -6.16 | 4 |
| pct_scalp | 771 | 40.2% | n/a | -123.27 | -0.160 | +1.56 / -1.32 | 11 |
| scalp | 343 | 41.1% | n/a | -97.04 | -0.283 | +0.95 / -1.14 | 15 |
| ALL | 5776 | 56.3% | n/a | -47.69 | -0.008 | +2.91 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
