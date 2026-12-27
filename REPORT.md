# BTC 5m paper trading report

Updated: 2026-12-27 12:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 49 | 51.0% | 52.1% | -7.83 | -0.160 | +4.51 / -5.02 | 3 |
| control_random | 4527 | 47.9% | 49.0% | -669.71 | -0.148 | +2.90 / -2.95 | 15 |
| fade | 206 | 26.2% | 20.7% | +107.56 | +0.522 | +7.82 / -2.07 | 17 |
| fair_03 | 5130 | 40.5% | 39.6% | +266.87 | +0.052 | +4.74 / -3.13 | 14 |
| fair_10 | 4538 | 38.7% | 35.8% | +1118.83 | +0.247 | +5.27 / -2.93 | 15 |
| fair_fav | 3414 | 69.4% | 67.0% | +674.37 | +0.198 | +3.03 / -6.24 | 6 |
| late_favorite | 1143 | 89.0% | 87.6% | +137.00 | +0.120 | +1.21 / -8.71 | 3 |
| maker_fav | 987 | 71.4% | 87.2% | -1559.00 | -1.580 | +1.24 / -8.64 | 5 |
| momentum | 897 | 61.3% | 59.7% | +98.60 | +0.110 | +3.86 / -5.84 | 8 |
| pct_scalp | 2776 | 46.6% | n/a | -472.34 | -0.170 | +1.96 / -2.03 | 11 |
| scalp | 381 | 54.6% | n/a | +19.76 | +0.052 | +1.60 / -1.81 | 9 |
| ALL | 24048 | 50.8% | n/a | -285.89 | -0.012 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
