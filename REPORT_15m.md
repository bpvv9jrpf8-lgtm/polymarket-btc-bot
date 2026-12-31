# BTC 15m paper trading report

Updated: 2026-12-31 14:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 55.9% | 57.9% | -8.40 | -0.247 | +4.03 / -5.67 | 4 |
| control_random | 1886 | 49.2% | 49.5% | -123.53 | -0.066 | +3.32 / -3.35 | 12 |
| fade | 11 | 27.3% | 23.2% | +4.09 | +0.372 | +7.46 / -2.29 | 5 |
| fair_03 | 2070 | 50.4% | 49.2% | +164.57 | +0.080 | +4.20 / -4.12 | 12 |
| fair_10 | 1797 | 49.7% | 44.8% | +795.35 | +0.443 | +4.63 / -3.70 | 13 |
| fair_fav | 1895 | 68.1% | 64.8% | +549.00 | +0.290 | +3.30 / -6.14 | 5 |
| late_favorite | 857 | 86.3% | 87.0% | -76.30 | -0.089 | +1.26 / -8.64 | 3 |
| maker_fav | 982 | 81.4% | 86.3% | -483.30 | -0.492 | +1.36 / -8.58 | 3 |
| momentum | 1057 | 66.4% | 62.2% | +390.43 | +0.369 | +3.68 / -6.19 | 4 |
| pct_scalp | 1732 | 37.6% | n/a | -398.95 | -0.230 | +1.55 / -1.30 | 14 |
| scalp | 714 | 45.9% | n/a | -61.98 | -0.087 | +1.07 / -1.07 | 15 |
| ALL | 13035 | 56.8% | n/a | +750.99 | +0.058 | +2.96 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
