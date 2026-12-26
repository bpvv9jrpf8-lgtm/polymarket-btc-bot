# BTC 5m paper trading report

Updated: 2026-12-26 18:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 48 | 50.0% | 52.3% | -13.38 | -0.279 | +4.46 / -5.02 | 3 |
| control_random | 4374 | 47.9% | 49.1% | -649.16 | -0.148 | +2.90 / -2.95 | 15 |
| fade | 195 | 25.6% | 20.7% | +90.33 | +0.463 | +7.83 / -2.08 | 17 |
| fair_03 | 4979 | 40.3% | 39.4% | +277.03 | +0.056 | +4.75 / -3.11 | 14 |
| fair_10 | 4403 | 38.6% | 35.6% | +1155.66 | +0.262 | +5.29 / -2.90 | 15 |
| fair_fav | 3298 | 69.6% | 67.1% | +713.94 | +0.216 | +3.02 / -6.23 | 6 |
| late_favorite | 1112 | 89.0% | 87.6% | +138.70 | +0.125 | +1.21 / -8.71 | 3 |
| maker_fav | 955 | 71.5% | 87.3% | -1503.20 | -1.574 | +1.24 / -8.64 | 5 |
| momentum | 886 | 61.4% | 59.8% | +101.84 | +0.115 | +3.86 / -5.85 | 8 |
| pct_scalp | 2677 | 46.5% | n/a | -474.87 | -0.177 | +1.95 / -2.03 | 11 |
| scalp | 373 | 54.4% | n/a | +16.45 | +0.044 | +1.61 / -1.82 | 9 |
| ALL | 23300 | 50.8% | n/a | -146.65 | -0.006 | +3.29 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
