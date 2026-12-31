# BTC 5m paper trading report

Updated: 2026-12-31 20:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 56 | 51.8% | 52.8% | -8.28 | -0.148 | +4.48 / -5.12 | 3 |
| control_random | 5296 | 47.7% | 49.0% | -861.19 | -0.163 | +2.92 / -2.97 | 15 |
| fade | 248 | 24.6% | 20.7% | +87.92 | +0.355 | +7.83 / -2.08 | 17 |
| fair_03 | 5963 | 40.2% | 39.6% | +148.13 | +0.025 | +4.72 / -3.14 | 14 |
| fair_10 | 5284 | 38.6% | 35.9% | +1252.40 | +0.237 | +5.25 / -2.92 | 15 |
| fair_fav | 3994 | 69.5% | 66.9% | +860.09 | +0.215 | +3.04 / -6.23 | 6 |
| late_favorite | 1318 | 88.3% | 87.6% | +68.13 | +0.052 | +1.21 / -8.71 | 3 |
| maker_fav | 1154 | 72.0% | 87.2% | -1757.00 | -1.523 | +1.24 / -8.64 | 5 |
| momentum | 1003 | 62.0% | 59.5% | +207.57 | +0.207 | +3.90 / -5.82 | 8 |
| pct_scalp | 3214 | 46.4% | n/a | -568.38 | -0.177 | +1.96 / -2.03 | 11 |
| scalp | 431 | 56.4% | n/a | +47.61 | +0.110 | +1.59 / -1.80 | 9 |
| ALL | 27961 | 50.7% | n/a | -523.01 | -0.019 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
