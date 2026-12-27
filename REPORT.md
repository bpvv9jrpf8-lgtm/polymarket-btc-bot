# BTC 5m paper trading report

Updated: 2026-12-27 00:40 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 48 | 50.0% | 52.3% | -13.38 | -0.279 | +4.46 / -5.02 | 3 |
| control_random | 4421 | 47.9% | 49.1% | -670.93 | -0.152 | +2.90 / -2.96 | 15 |
| fade | 196 | 26.0% | 20.7% | +98.09 | +0.500 | +7.83 / -2.08 | 17 |
| fair_03 | 5025 | 40.4% | 39.4% | +280.24 | +0.056 | +4.74 / -3.12 | 14 |
| fair_10 | 4442 | 38.7% | 35.7% | +1134.70 | +0.255 | +5.28 / -2.91 | 15 |
| fair_fav | 3336 | 69.5% | 67.0% | +690.05 | +0.207 | +3.02 / -6.23 | 6 |
| late_favorite | 1120 | 88.9% | 87.6% | +127.83 | +0.114 | +1.21 / -8.71 | 3 |
| maker_fav | 963 | 71.5% | 87.3% | -1512.40 | -1.571 | +1.24 / -8.64 | 5 |
| momentum | 887 | 61.4% | 59.8% | +105.39 | +0.119 | +3.86 / -5.85 | 8 |
| pct_scalp | 2707 | 46.4% | n/a | -487.41 | -0.180 | +1.95 / -2.03 | 11 |
| scalp | 374 | 54.5% | n/a | +18.38 | +0.049 | +1.61 / -1.82 | 9 |
| ALL | 23519 | 50.8% | n/a | -229.44 | -0.010 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
