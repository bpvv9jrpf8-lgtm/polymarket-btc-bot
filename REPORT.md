# BTC 5m paper trading report

Updated: 2026-12-27 06:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 48 | 50.0% | 52.3% | -13.38 | -0.279 | +4.46 / -5.02 | 3 |
| control_random | 4479 | 47.9% | 49.1% | -681.01 | -0.152 | +2.90 / -2.95 | 15 |
| fade | 201 | 26.4% | 20.7% | +108.03 | +0.537 | +7.83 / -2.07 | 17 |
| fair_03 | 5082 | 40.5% | 39.5% | +298.17 | +0.059 | +4.74 / -3.13 | 14 |
| fair_10 | 4493 | 38.8% | 35.8% | +1145.49 | +0.255 | +5.27 / -2.92 | 15 |
| fair_fav | 3381 | 69.5% | 67.1% | +683.34 | +0.202 | +3.03 / -6.24 | 6 |
| late_favorite | 1138 | 89.0% | 87.5% | +141.80 | +0.125 | +1.22 / -8.71 | 3 |
| maker_fav | 980 | 71.7% | 87.2% | -1519.80 | -1.551 | +1.24 / -8.64 | 5 |
| momentum | 892 | 61.3% | 59.8% | +97.05 | +0.109 | +3.86 / -5.84 | 8 |
| pct_scalp | 2746 | 46.5% | n/a | -479.18 | -0.174 | +1.96 / -2.03 | 11 |
| scalp | 378 | 54.2% | n/a | +14.49 | +0.038 | +1.60 / -1.81 | 9 |
| ALL | 23818 | 50.9% | n/a | -205.01 | -0.009 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
