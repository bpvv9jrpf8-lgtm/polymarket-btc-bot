# BTC 5m paper trading report

Updated: 2026-12-31 14:41 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 56 | 51.8% | 52.8% | -8.28 | -0.148 | +4.48 / -5.12 | 3 |
| control_random | 5242 | 47.7% | 49.0% | -840.34 | -0.160 | +2.92 / -2.97 | 15 |
| fade | 246 | 24.8% | 20.7% | +92.09 | +0.374 | +7.83 / -2.08 | 17 |
| fair_03 | 5907 | 40.2% | 39.6% | +117.67 | +0.020 | +4.72 / -3.14 | 14 |
| fair_10 | 5229 | 38.6% | 35.9% | +1198.13 | +0.229 | +5.26 / -2.93 | 15 |
| fair_fav | 3951 | 69.4% | 67.0% | +806.78 | +0.204 | +3.04 / -6.23 | 6 |
| late_favorite | 1299 | 88.5% | 87.6% | +83.87 | +0.065 | +1.21 / -8.71 | 3 |
| maker_fav | 1139 | 71.9% | 87.3% | -1748.90 | -1.535 | +1.24 / -8.64 | 5 |
| momentum | 990 | 61.7% | 59.5% | +175.81 | +0.178 | +3.90 / -5.82 | 8 |
| pct_scalp | 3178 | 46.4% | n/a | -573.33 | -0.180 | +1.96 / -2.03 | 11 |
| scalp | 427 | 56.2% | n/a | +45.69 | +0.107 | +1.60 / -1.80 | 9 |
| ALL | 27664 | 50.7% | n/a | -650.82 | -0.024 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
