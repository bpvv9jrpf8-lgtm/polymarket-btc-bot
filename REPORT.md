# BTC 5m paper trading report

Updated: 2026-12-29 10:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4833 | 47.6% | 48.9% | -782.00 | -0.162 | +2.92 / -2.96 | 15 |
| fade | 215 | 26.0% | 20.6% | +109.87 | +0.511 | +7.82 / -2.06 | 17 |
| fair_03 | 5463 | 40.2% | 39.6% | +114.47 | +0.021 | +4.73 / -3.14 | 14 |
| fair_10 | 4837 | 38.6% | 35.8% | +1139.97 | +0.236 | +5.26 / -2.93 | 15 |
| fair_fav | 3642 | 69.4% | 67.0% | +701.07 | +0.192 | +3.03 / -6.24 | 6 |
| late_favorite | 1211 | 88.8% | 87.6% | +117.72 | +0.097 | +1.21 / -8.72 | 3 |
| maker_fav | 1055 | 71.7% | 87.3% | -1645.50 | -1.560 | +1.24 / -8.65 | 5 |
| momentum | 925 | 61.4% | 59.7% | +115.71 | +0.125 | +3.87 / -5.83 | 8 |
| pct_scalp | 2944 | 46.3% | n/a | -542.01 | -0.184 | +1.96 / -2.03 | 11 |
| scalp | 397 | 55.4% | n/a | +30.09 | +0.076 | +1.59 / -1.81 | 9 |
| ALL | 25573 | 50.7% | n/a | -650.25 | -0.025 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
