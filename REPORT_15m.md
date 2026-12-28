# BTC 15m paper trading report

Updated: 2026-12-28 22:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 30 | 56.7% | 58.1% | -5.69 | -0.190 | +4.00 / -5.67 | 3 |
| control_random | 1670 | 49.5% | 49.4% | -36.67 | -0.022 | +3.37 / -3.35 | 12 |
| fade | 8 | 12.5% | 22.5% | -8.29 | -1.036 | +7.46 / -2.25 | 5 |
| fair_03 | 1835 | 50.4% | 49.3% | +114.75 | +0.063 | +4.20 / -4.13 | 12 |
| fair_10 | 1597 | 49.7% | 45.1% | +660.20 | +0.413 | +4.61 / -3.73 | 13 |
| fair_fav | 1678 | 68.1% | 64.9% | +461.38 | +0.275 | +3.28 / -6.14 | 5 |
| late_favorite | 765 | 85.9% | 86.9% | -99.14 | -0.130 | +1.27 / -8.62 | 3 |
| maker_fav | 864 | 80.6% | 86.3% | -496.00 | -0.574 | +1.36 / -8.57 | 3 |
| momentum | 953 | 66.5% | 62.3% | +354.34 | +0.372 | +3.68 / -6.20 | 4 |
| pct_scalp | 1536 | 37.7% | n/a | -338.21 | -0.220 | +1.55 / -1.29 | 12 |
| scalp | 640 | 44.8% | n/a | -75.95 | -0.119 | +1.06 / -1.08 | 15 |
| ALL | 11576 | 56.7% | n/a | +530.73 | +0.046 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
