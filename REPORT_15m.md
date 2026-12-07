# BTC 15m paper trading report

Updated: 2026-12-07 08:46 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 75.0% | 58.8% | +6.30 | +1.575 | +4.02 / -5.75 | 1 |
| control_random | 281 | 54.8% | 52.2% | +64.73 | +0.230 | +3.16 / -3.32 | 6 |
| fair_03 | 315 | 46.0% | 46.1% | -15.03 | -0.048 | +4.40 / -3.84 | 11 |
| fair_10 | 274 | 47.1% | 42.8% | +106.66 | +0.389 | +4.74 / -3.48 | 12 |
| fair_fav | 273 | 66.3% | 66.4% | -15.59 | -0.057 | +3.09 / -6.25 | 4 |
| late_favorite | 113 | 89.4% | 87.1% | +22.80 | +0.202 | +1.24 / -8.58 | 1 |
| maker_fav | 129 | 82.2% | 86.3% | -53.90 | -0.418 | +1.35 / -8.56 | 2 |
| momentum | 178 | 63.5% | 61.4% | +29.33 | +0.165 | +3.74 / -6.04 | 4 |
| pct_scalp | 255 | 43.1% | n/a | -20.32 | -0.080 | +1.60 / -1.35 | 10 |
| scalp | 111 | 45.9% | n/a | -21.10 | -0.190 | +0.89 / -1.11 | 10 |
| ALL | 1933 | 56.5% | n/a | +103.88 | +0.054 | +2.95 / -3.71 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
