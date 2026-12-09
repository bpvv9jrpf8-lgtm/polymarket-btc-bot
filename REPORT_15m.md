# BTC 15m paper trading report

Updated: 2026-12-09 06:16 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 71.4% | 61.0% | +6.96 | +0.994 | +3.81 / -6.05 | 1 |
| control_random | 380 | 51.3% | 51.6% | -22.65 | -0.060 | +3.20 / -3.50 | 12 |
| fair_03 | 424 | 47.6% | 48.1% | -39.71 | -0.094 | +4.27 / -4.06 | 11 |
| fair_10 | 370 | 46.2% | 43.9% | +69.82 | +0.189 | +4.66 / -3.65 | 12 |
| fair_fav | 376 | 66.0% | 65.7% | -8.42 | -0.022 | +3.18 / -6.23 | 4 |
| late_favorite | 157 | 87.9% | 87.0% | +9.95 | +0.063 | +1.25 / -8.56 | 1 |
| maker_fav | 178 | 79.2% | 86.2% | -125.10 | -0.703 | +1.35 / -8.52 | 2 |
| momentum | 250 | 62.4% | 61.7% | +5.18 | +0.021 | +3.72 / -6.13 | 4 |
| pct_scalp | 350 | 41.1% | n/a | -50.21 | -0.143 | +1.59 / -1.35 | 11 |
| scalp | 159 | 40.3% | n/a | -44.47 | -0.280 | +0.92 / -1.09 | 10 |
| ALL | 2651 | 55.2% | n/a | -198.66 | -0.075 | +2.95 / -3.81 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
