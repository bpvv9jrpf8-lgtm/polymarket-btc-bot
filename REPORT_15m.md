# BTC 15m paper trading report

Updated: 2026-12-30 15:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 55.9% | 57.9% | -8.40 | -0.247 | +4.03 / -5.67 | 4 |
| control_random | 1812 | 49.2% | 49.4% | -89.70 | -0.050 | +3.36 / -3.35 | 12 |
| fade | 11 | 27.3% | 23.2% | +4.09 | +0.372 | +7.46 / -2.29 | 5 |
| fair_03 | 1985 | 50.4% | 49.3% | +132.31 | +0.067 | +4.20 / -4.13 | 12 |
| fair_10 | 1728 | 49.9% | 45.0% | +776.85 | +0.450 | +4.62 / -3.71 | 13 |
| fair_fav | 1819 | 68.2% | 64.8% | +523.71 | +0.288 | +3.29 / -6.15 | 5 |
| late_favorite | 826 | 86.1% | 87.0% | -94.70 | -0.115 | +1.26 / -8.63 | 3 |
| maker_fav | 941 | 81.1% | 86.3% | -489.00 | -0.520 | +1.36 / -8.57 | 3 |
| momentum | 1020 | 66.4% | 62.3% | +363.63 | +0.356 | +3.68 / -6.20 | 4 |
| pct_scalp | 1664 | 37.6% | n/a | -383.74 | -0.231 | +1.55 / -1.30 | 14 |
| scalp | 688 | 46.1% | n/a | -56.52 | -0.082 | +1.08 / -1.07 | 15 |
| ALL | 12528 | 56.8% | n/a | +678.54 | +0.054 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
