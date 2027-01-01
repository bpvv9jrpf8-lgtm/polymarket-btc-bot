# BTC 5m paper trading report

Updated: 2027-01-01 13:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 57 | 52.6% | 52.8% | -3.54 | -0.062 | +4.49 / -5.12 | 3 |
| control_random | 5440 | 47.8% | 49.0% | -800.38 | -0.147 | +2.92 / -2.96 | 15 |
| fade | 260 | 24.2% | 20.6% | +86.26 | +0.332 | +7.86 / -2.07 | 17 |
| fair_03 | 6115 | 40.3% | 39.6% | +176.29 | +0.029 | +4.72 / -3.14 | 14 |
| fair_10 | 5426 | 38.6% | 35.9% | +1229.87 | +0.227 | +5.25 / -2.93 | 15 |
| fair_fav | 4093 | 69.5% | 66.9% | +895.10 | +0.219 | +3.05 / -6.23 | 6 |
| late_favorite | 1339 | 88.3% | 87.6% | +75.93 | +0.057 | +1.21 / -8.71 | 3 |
| maker_fav | 1179 | 72.0% | 87.3% | -1797.20 | -1.524 | +1.24 / -8.64 | 5 |
| momentum | 1011 | 62.1% | 59.5% | +218.20 | +0.216 | +3.89 / -5.82 | 8 |
| pct_scalp | 3302 | 46.5% | n/a | -572.83 | -0.173 | +1.96 / -2.02 | 11 |
| scalp | 439 | 56.7% | n/a | +52.49 | +0.120 | +1.58 / -1.80 | 9 |
| ALL | 28661 | 50.7% | n/a | -439.80 | -0.015 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
