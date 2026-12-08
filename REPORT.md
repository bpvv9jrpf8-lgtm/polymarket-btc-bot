# BTC 5m paper trading report

Updated: 2026-12-08 01:56 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 54.5% | 51.1% | +3.26 | +0.296 | +4.32 / -4.53 | 2 |
| control_random | 914 | 47.6% | 49.2% | -175.46 | -0.192 | +2.81 / -2.92 | 12 |
| fade | 39 | 20.5% | 21.2% | -3.84 | -0.098 | +7.74 / -2.12 | 8 |
| fair_03 | 1316 | 38.9% | 38.0% | +68.85 | +0.052 | +4.90 / -3.03 | 12 |
| fair_10 | 1167 | 35.6% | 33.8% | +160.96 | +0.138 | +5.49 / -2.81 | 15 |
| fair_fav | 753 | 69.3% | 66.7% | +163.69 | +0.217 | +3.07 / -6.23 | 6 |
| late_favorite | 287 | 90.9% | 87.4% | +96.38 | +0.336 | +1.24 / -8.75 | 2 |
| maker_fav | 207 | 70.0% | 87.2% | -355.20 | -1.716 | +1.25 / -8.65 | 4 |
| momentum | 334 | 60.5% | 58.7% | +42.70 | +0.128 | +3.99 / -5.78 | 6 |
| pct_scalp | 627 | 47.4% | n/a | -95.25 | -0.152 | +1.98 / -2.07 | 7 |
| scalp | 124 | 49.2% | n/a | -22.91 | -0.185 | +1.56 / -1.87 | 9 |
| ALL | 5779 | 49.6% | n/a | -116.82 | -0.020 | +3.39 / -3.37 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
