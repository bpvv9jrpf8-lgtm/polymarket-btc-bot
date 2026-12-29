# BTC 5m paper trading report

Updated: 2026-12-29 04:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4791 | 47.6% | 48.9% | -778.88 | -0.163 | +2.91 / -2.96 | 15 |
| fade | 214 | 25.7% | 20.6% | +102.10 | +0.477 | +7.82 / -2.06 | 17 |
| fair_03 | 5414 | 40.3% | 39.6% | +157.29 | +0.029 | +4.73 / -3.14 | 14 |
| fair_10 | 4794 | 38.7% | 35.9% | +1170.03 | +0.244 | +5.26 / -2.92 | 15 |
| fair_fav | 3607 | 69.4% | 67.0% | +722.00 | +0.200 | +3.03 / -6.24 | 6 |
| late_favorite | 1204 | 88.7% | 87.6% | +107.70 | +0.089 | +1.21 / -8.72 | 3 |
| maker_fav | 1043 | 71.7% | 87.3% | -1620.20 | -1.553 | +1.24 / -8.65 | 5 |
| momentum | 922 | 61.4% | 59.7% | +111.07 | +0.120 | +3.86 / -5.83 | 8 |
| pct_scalp | 2918 | 46.5% | n/a | -516.58 | -0.177 | +1.96 / -2.04 | 11 |
| scalp | 396 | 55.6% | n/a | +32.78 | +0.083 | +1.59 / -1.81 | 9 |
| ALL | 25354 | 50.7% | n/a | -522.32 | -0.021 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
