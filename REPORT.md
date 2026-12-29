# BTC 5m paper trading report

Updated: 2026-12-29 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4930 | 47.6% | 48.8% | -774.59 | -0.157 | +2.93 / -2.96 | 15 |
| fade | 219 | 25.6% | 20.6% | +100.83 | +0.460 | +7.82 / -2.07 | 17 |
| fair_03 | 5565 | 40.3% | 39.6% | +168.81 | +0.030 | +4.73 / -3.14 | 14 |
| fair_10 | 4928 | 38.7% | 35.9% | +1189.39 | +0.241 | +5.26 / -2.93 | 15 |
| fair_fav | 3717 | 69.4% | 67.0% | +753.60 | +0.203 | +3.04 / -6.24 | 6 |
| late_favorite | 1240 | 88.6% | 87.5% | +106.71 | +0.086 | +1.22 / -8.72 | 3 |
| maker_fav | 1077 | 71.9% | 87.3% | -1658.20 | -1.540 | +1.24 / -8.65 | 5 |
| momentum | 941 | 61.3% | 59.7% | +110.14 | +0.117 | +3.87 / -5.83 | 8 |
| pct_scalp | 3001 | 46.2% | n/a | -557.66 | -0.186 | +1.96 / -2.03 | 11 |
| scalp | 408 | 55.6% | n/a | +35.17 | +0.086 | +1.60 / -1.81 | 9 |
| ALL | 26077 | 50.7% | n/a | -535.44 | -0.021 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
