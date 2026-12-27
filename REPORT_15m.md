# BTC 15m paper trading report

Updated: 2026-12-27 06:16 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 29 | 58.6% | 58.6% | -1.44 | -0.050 | +4.00 / -5.79 | 3 |
| control_random | 1551 | 49.1% | 49.1% | -54.08 | -0.035 | +3.39 / -3.35 | 12 |
| fade | 8 | 12.5% | 22.5% | -8.29 | -1.036 | +7.46 / -2.25 | 5 |
| fair_03 | 1705 | 49.6% | 49.3% | -29.20 | -0.017 | +4.19 / -4.16 | 12 |
| fair_10 | 1487 | 48.7% | 44.9% | +493.27 | +0.332 | +4.63 / -3.75 | 13 |
| fair_fav | 1560 | 67.8% | 64.9% | +377.06 | +0.242 | +3.28 / -6.15 | 4 |
| late_favorite | 703 | 86.2% | 87.0% | -70.26 | -0.100 | +1.27 / -8.63 | 3 |
| maker_fav | 797 | 80.4% | 86.3% | -469.10 | -0.589 | +1.36 / -8.58 | 3 |
| momentum | 897 | 65.6% | 62.3% | +248.22 | +0.277 | +3.68 / -6.20 | 4 |
| pct_scalp | 1438 | 38.0% | n/a | -296.89 | -0.206 | +1.55 / -1.28 | 11 |
| scalp | 606 | 44.2% | n/a | -85.54 | -0.141 | +1.04 / -1.08 | 15 |
| ALL | 10781 | 56.2% | n/a | +103.75 | +0.010 | +2.96 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
