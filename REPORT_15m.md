# BTC 15m paper trading report

Updated: 2026-12-09 12:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 71.4% | 61.0% | +6.96 | +0.994 | +3.81 / -6.05 | 1 |
| control_random | 396 | 51.5% | 51.5% | -11.91 | -0.030 | +3.24 / -3.50 | 12 |
| fair_03 | 445 | 49.0% | 48.4% | +7.90 | +0.018 | +4.29 / -4.08 | 11 |
| fair_10 | 389 | 46.5% | 44.0% | +82.49 | +0.212 | +4.65 / -3.65 | 12 |
| fair_fav | 397 | 66.2% | 65.7% | +5.79 | +0.015 | +3.21 / -6.26 | 4 |
| late_favorite | 164 | 88.4% | 87.0% | +18.79 | +0.115 | +1.25 / -8.56 | 1 |
| maker_fav | 185 | 79.5% | 86.2% | -124.50 | -0.673 | +1.35 / -8.51 | 2 |
| momentum | 264 | 63.3% | 61.8% | +26.40 | +0.100 | +3.71 / -6.12 | 4 |
| pct_scalp | 371 | 41.0% | n/a | -57.66 | -0.155 | +1.59 / -1.37 | 11 |
| scalp | 169 | 38.5% | n/a | -52.50 | -0.311 | +0.93 / -1.08 | 10 |
| ALL | 2787 | 55.5% | n/a | -98.23 | -0.035 | +2.98 / -3.79 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
