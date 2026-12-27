# BTC 15m paper trading report

Updated: 2026-12-27 12:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 29 | 58.6% | 58.6% | -1.44 | -0.050 | +4.00 / -5.79 | 3 |
| control_random | 1572 | 49.2% | 49.2% | -44.71 | -0.028 | +3.40 / -3.36 | 12 |
| fade | 8 | 12.5% | 22.5% | -8.29 | -1.036 | +7.46 / -2.25 | 5 |
| fair_03 | 1727 | 49.6% | 49.3% | -13.64 | -0.008 | +4.20 / -4.16 | 12 |
| fair_10 | 1509 | 48.8% | 44.9% | +523.85 | +0.347 | +4.64 / -3.74 | 13 |
| fair_fav | 1580 | 67.5% | 64.9% | +341.41 | +0.216 | +3.28 / -6.15 | 5 |
| late_favorite | 712 | 86.0% | 87.0% | -87.59 | -0.123 | +1.27 / -8.62 | 3 |
| maker_fav | 809 | 80.1% | 86.3% | -504.30 | -0.623 | +1.35 / -8.57 | 3 |
| momentum | 905 | 65.6% | 62.4% | +253.86 | +0.281 | +3.68 / -6.20 | 4 |
| pct_scalp | 1452 | 37.9% | n/a | -307.33 | -0.212 | +1.55 / -1.29 | 11 |
| scalp | 613 | 44.4% | n/a | -83.24 | -0.136 | +1.04 / -1.08 | 15 |
| ALL | 10916 | 56.1% | n/a | +68.59 | +0.006 | +2.97 / -3.79 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
