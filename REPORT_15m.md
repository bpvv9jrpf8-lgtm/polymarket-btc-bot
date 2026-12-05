# BTC 15m paper trading report

Updated: 2026-12-05 11:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 66.7% | 61.3% | +1.45 | +0.484 | +3.60 / -5.75 | 1 |
| control_random | 151 | 53.6% | 50.1% | +48.19 | +0.319 | +3.04 / -2.82 | 5 |
| fair_03 | 172 | 48.8% | 47.1% | +22.61 | +0.131 | +4.32 / -3.87 | 11 |
| fair_10 | 147 | 45.6% | 42.7% | +36.68 | +0.250 | +4.64 / -3.43 | 12 |
| fair_fav | 146 | 67.8% | 66.2% | +17.37 | +0.119 | +3.14 / -6.24 | 4 |
| late_favorite | 60 | 85.0% | 87.9% | -18.81 | -0.314 | +1.15 / -8.63 | 1 |
| maker_fav | 70 | 81.4% | 86.6% | -35.90 | -0.513 | +1.32 / -8.56 | 1 |
| momentum | 92 | 64.1% | 60.8% | +25.96 | +0.282 | +3.80 / -6.00 | 2 |
| pct_scalp | 144 | 47.2% | n/a | +9.85 | +0.068 | +1.62 / -1.32 | 7 |
| scalp | 63 | 49.2% | n/a | -12.16 | -0.193 | +0.81 / -1.17 | 10 |
| ALL | 1048 | 57.2% | n/a | +95.24 | +0.091 | +2.89 / -3.64 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
