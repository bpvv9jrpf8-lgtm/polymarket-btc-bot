# BTC 5m paper trading report

Updated: 2026-12-23 16:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 3782 | 47.8% | 48.8% | -506.62 | -0.134 | +2.92 / -2.93 | 15 |
| fade | 171 | 25.7% | 20.7% | +80.42 | +0.470 | +7.81 / -2.07 | 17 |
| fair_03 | 4348 | 40.1% | 39.2% | +218.19 | +0.050 | +4.79 / -3.12 | 14 |
| fair_10 | 3852 | 38.2% | 35.3% | +945.65 | +0.245 | +5.33 / -2.90 | 15 |
| fair_fav | 2862 | 69.4% | 67.0% | +571.64 | +0.200 | +3.03 / -6.23 | 6 |
| late_favorite | 963 | 88.6% | 87.5% | +77.72 | +0.081 | +1.21 / -8.68 | 3 |
| maker_fav | 840 | 72.0% | 87.3% | -1281.50 | -1.526 | +1.24 / -8.65 | 5 |
| momentum | 817 | 60.5% | 59.7% | +23.27 | +0.028 | +3.88 / -5.86 | 8 |
| pct_scalp | 2349 | 46.1% | n/a | -472.55 | -0.201 | +1.96 / -2.05 | 11 |
| scalp | 338 | 55.0% | n/a | +20.39 | +0.060 | +1.62 / -1.84 | 9 |
| ALL | 20367 | 50.5% | n/a | -330.93 | -0.016 | +3.31 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
