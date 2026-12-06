# BTC 15m paper trading report

Updated: 2026-12-06 04:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 66.7% | 61.3% | +1.45 | +0.484 | +3.60 / -5.75 | 1 |
| control_random | 189 | 53.4% | 51.9% | +23.65 | +0.125 | +3.06 / -3.24 | 5 |
| fair_03 | 216 | 47.7% | 46.1% | +25.90 | +0.120 | +4.41 / -3.79 | 11 |
| fair_10 | 186 | 46.2% | 42.1% | +70.07 | +0.377 | +4.73 / -3.37 | 12 |
| fair_fav | 185 | 67.0% | 66.0% | +10.13 | +0.055 | +3.13 / -6.19 | 4 |
| late_favorite | 76 | 88.2% | 87.4% | +3.98 | +0.052 | +1.22 / -8.63 | 1 |
| maker_fav | 86 | 80.2% | 86.7% | -55.80 | -0.649 | +1.30 / -8.56 | 1 |
| momentum | 121 | 64.5% | 61.3% | +32.37 | +0.268 | +3.77 / -6.09 | 3 |
| pct_scalp | 182 | 47.8% | n/a | +18.96 | +0.104 | +1.61 / -1.27 | 8 |
| scalp | 83 | 48.2% | n/a | -17.54 | -0.211 | +0.81 / -1.16 | 10 |
| ALL | 1327 | 57.0% | n/a | +113.17 | +0.085 | +2.91 / -3.67 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
