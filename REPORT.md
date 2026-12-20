# BTC 5m paper trading report

Updated: 2026-12-20 07:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 3120 | 47.9% | 49.0% | -421.60 | -0.135 | +2.90 / -2.93 | 15 |
| fade | 141 | 28.4% | 20.7% | +103.54 | +0.734 | +7.81 / -2.07 | 10 |
| fair_03 | 3651 | 39.5% | 38.9% | +79.42 | +0.022 | +4.81 / -3.10 | 14 |
| fair_10 | 3223 | 37.4% | 35.1% | +625.51 | +0.194 | +5.36 / -2.90 | 15 |
| fair_fav | 2358 | 69.0% | 67.1% | +345.40 | +0.146 | +3.01 / -6.22 | 6 |
| late_favorite | 807 | 88.6% | 87.6% | +60.81 | +0.075 | +1.21 / -8.72 | 3 |
| maker_fav | 708 | 71.3% | 87.3% | -1129.80 | -1.596 | +1.24 / -8.65 | 5 |
| momentum | 705 | 60.6% | 59.7% | +24.66 | +0.035 | +3.87 / -5.86 | 8 |
| pct_scalp | 1944 | 46.0% | n/a | -397.70 | -0.205 | +1.97 / -2.06 | 11 |
| scalp | 292 | 54.1% | n/a | +7.18 | +0.025 | +1.61 / -1.85 | 9 |
| ALL | 16983 | 50.2% | n/a | -705.58 | -0.042 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
