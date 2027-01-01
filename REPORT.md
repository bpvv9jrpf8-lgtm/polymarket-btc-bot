# BTC 5m paper trading report

Updated: 2027-01-01 02:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 56 | 51.8% | 52.8% | -8.28 | -0.148 | +4.48 / -5.12 | 3 |
| control_random | 5343 | 47.7% | 49.0% | -855.98 | -0.160 | +2.92 / -2.97 | 15 |
| fade | 249 | 24.5% | 20.7% | +85.38 | +0.343 | +7.83 / -2.09 | 17 |
| fair_03 | 6014 | 40.4% | 39.6% | +221.09 | +0.037 | +4.73 / -3.14 | 14 |
| fair_10 | 5332 | 38.7% | 35.9% | +1302.55 | +0.244 | +5.26 / -2.92 | 15 |
| fair_fav | 4031 | 69.5% | 66.9% | +868.86 | +0.216 | +3.04 / -6.23 | 6 |
| late_favorite | 1329 | 88.3% | 87.6% | +74.15 | +0.056 | +1.21 / -8.71 | 3 |
| maker_fav | 1162 | 72.0% | 87.2% | -1766.80 | -1.520 | +1.25 / -8.64 | 5 |
| momentum | 1010 | 62.2% | 59.5% | +224.74 | +0.223 | +3.89 / -5.81 | 8 |
| pct_scalp | 3246 | 46.2% | n/a | -610.74 | -0.188 | +1.96 / -2.03 | 11 |
| scalp | 435 | 56.6% | n/a | +50.23 | +0.115 | +1.58 / -1.80 | 9 |
| ALL | 28207 | 50.8% | n/a | -414.81 | -0.015 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
