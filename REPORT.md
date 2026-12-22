# BTC 5m paper trading report

Updated: 2026-12-22 11:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 42 | 50.0% | 52.2% | -11.18 | -0.266 | +4.40 / -4.93 | 3 |
| control_random | 3552 | 47.8% | 48.9% | -482.78 | -0.136 | +2.92 / -2.93 | 15 |
| fade | 165 | 26.1% | 20.6% | +84.14 | +0.510 | +7.82 / -2.07 | 17 |
| fair_03 | 4113 | 39.7% | 39.1% | +103.11 | +0.025 | +4.80 / -3.12 | 14 |
| fair_10 | 3635 | 38.0% | 35.3% | +843.41 | +0.232 | +5.35 / -2.91 | 15 |
| fair_fav | 2682 | 68.9% | 67.0% | +399.44 | +0.149 | +3.03 / -6.23 | 6 |
| late_favorite | 908 | 88.4% | 87.6% | +54.74 | +0.060 | +1.21 / -8.70 | 3 |
| maker_fav | 793 | 71.6% | 87.3% | -1240.90 | -1.565 | +1.24 / -8.65 | 5 |
| momentum | 776 | 60.3% | 59.7% | +11.99 | +0.015 | +3.87 / -5.85 | 8 |
| pct_scalp | 2220 | 45.9% | n/a | -471.89 | -0.213 | +1.96 / -2.05 | 11 |
| scalp | 326 | 54.3% | n/a | +8.17 | +0.025 | +1.61 / -1.86 | 9 |
| ALL | 19212 | 50.3% | n/a | -701.75 | -0.037 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
