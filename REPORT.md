# BTC 5m paper trading report

Updated: 2026-12-29 16:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4878 | 47.6% | 48.9% | -761.77 | -0.156 | +2.92 / -2.95 | 15 |
| fade | 218 | 25.7% | 20.6% | +103.36 | +0.474 | +7.82 / -2.07 | 17 |
| fair_03 | 5509 | 40.3% | 39.6% | +141.57 | +0.026 | +4.72 / -3.14 | 14 |
| fair_10 | 4880 | 38.6% | 35.9% | +1142.82 | +0.234 | +5.26 / -2.92 | 15 |
| fair_fav | 3671 | 69.4% | 67.0% | +718.98 | +0.196 | +3.03 / -6.24 | 6 |
| late_favorite | 1223 | 88.7% | 87.6% | +113.83 | +0.093 | +1.21 / -8.72 | 3 |
| maker_fav | 1064 | 71.7% | 87.3% | -1655.50 | -1.556 | +1.24 / -8.65 | 5 |
| momentum | 933 | 61.4% | 59.6% | +119.63 | +0.128 | +3.87 / -5.83 | 8 |
| pct_scalp | 2967 | 46.3% | n/a | -544.40 | -0.183 | +1.96 / -2.03 | 11 |
| scalp | 401 | 55.6% | n/a | +33.46 | +0.083 | +1.60 / -1.82 | 9 |
| ALL | 25795 | 50.7% | n/a | -597.65 | -0.023 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
