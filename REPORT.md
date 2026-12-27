# BTC 5m paper trading report

Updated: 2026-12-27 23:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 50 | 50.0% | 52.3% | -14.18 | -0.284 | +4.51 / -5.07 | 3 |
| control_random | 4616 | 47.9% | 49.0% | -654.12 | -0.142 | +2.91 / -2.95 | 15 |
| fade | 210 | 25.7% | 20.6% | +99.43 | +0.473 | +7.82 / -2.07 | 17 |
| fair_03 | 5224 | 40.5% | 39.6% | +270.79 | +0.052 | +4.73 / -3.14 | 14 |
| fair_10 | 4624 | 38.8% | 35.9% | +1152.27 | +0.249 | +5.27 / -2.93 | 15 |
| fair_fav | 3482 | 69.5% | 67.0% | +716.35 | +0.206 | +3.04 / -6.24 | 6 |
| late_favorite | 1163 | 89.0% | 87.6% | +141.46 | +0.122 | +1.21 / -8.71 | 3 |
| maker_fav | 1002 | 71.7% | 87.2% | -1560.30 | -1.557 | +1.25 / -8.64 | 5 |
| momentum | 907 | 61.5% | 59.7% | +118.12 | +0.130 | +3.86 / -5.84 | 8 |
| pct_scalp | 2833 | 46.6% | n/a | -506.83 | -0.179 | +1.96 / -2.04 | 11 |
| scalp | 386 | 54.9% | n/a | +23.07 | +0.060 | +1.60 / -1.81 | 9 |
| ALL | 24497 | 50.9% | n/a | -213.95 | -0.009 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
