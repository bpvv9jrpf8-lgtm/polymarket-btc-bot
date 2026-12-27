# BTC 5m paper trading report

Updated: 2026-12-27 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 50 | 50.0% | 52.3% | -14.18 | -0.284 | +4.51 / -5.07 | 3 |
| control_random | 4571 | 48.0% | 49.1% | -627.40 | -0.137 | +2.91 / -2.95 | 15 |
| fade | 208 | 26.0% | 20.7% | +103.09 | +0.496 | +7.82 / -2.07 | 17 |
| fair_03 | 5179 | 40.6% | 39.6% | +302.60 | +0.058 | +4.73 / -3.14 | 14 |
| fair_10 | 4584 | 38.8% | 35.9% | +1142.99 | +0.249 | +5.27 / -2.93 | 15 |
| fair_fav | 3452 | 69.5% | 67.0% | +694.99 | +0.201 | +3.03 / -6.24 | 6 |
| late_favorite | 1156 | 88.9% | 87.5% | +133.50 | +0.115 | +1.21 / -8.71 | 3 |
| maker_fav | 994 | 71.5% | 87.2% | -1561.10 | -1.571 | +1.24 / -8.64 | 5 |
| momentum | 903 | 61.6% | 59.8% | +120.72 | +0.134 | +3.86 / -5.84 | 8 |
| pct_scalp | 2811 | 46.5% | n/a | -497.20 | -0.177 | +1.96 / -2.03 | 11 |
| scalp | 382 | 54.7% | n/a | +20.96 | +0.055 | +1.60 / -1.81 | 9 |
| ALL | 24290 | 50.9% | n/a | -181.03 | -0.007 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
