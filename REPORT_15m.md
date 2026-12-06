# BTC 15m paper trading report

Updated: 2026-12-06 10:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 66.7% | 61.3% | +1.45 | +0.484 | +3.60 / -5.75 | 1 |
| control_random | 208 | 52.9% | 51.5% | +22.21 | +0.107 | +3.23 / -3.40 | 6 |
| fair_03 | 238 | 47.5% | 46.6% | +10.25 | +0.043 | +4.41 / -3.90 | 11 |
| fair_10 | 206 | 46.6% | 42.5% | +76.86 | +0.373 | +4.75 / -3.44 | 12 |
| fair_fav | 207 | 65.7% | 66.3% | -21.99 | -0.106 | +3.10 / -6.24 | 4 |
| late_favorite | 89 | 88.8% | 87.3% | +10.68 | +0.120 | +1.23 / -8.68 | 1 |
| maker_fav | 100 | 79.0% | 86.6% | -76.40 | -0.764 | +1.31 / -8.58 | 2 |
| momentum | 134 | 63.4% | 61.3% | +21.54 | +0.161 | +3.76 / -6.08 | 3 |
| pct_scalp | 199 | 46.7% | n/a | +10.81 | +0.054 | +1.62 / -1.32 | 8 |
| scalp | 88 | 47.7% | n/a | -18.53 | -0.211 | +0.79 / -1.13 | 10 |
| ALL | 1472 | 56.7% | n/a | +36.89 | +0.025 | +2.92 / -3.77 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
