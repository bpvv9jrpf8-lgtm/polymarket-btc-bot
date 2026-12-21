# BTC 5m paper trading report

Updated: 2026-12-21 23:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 40 | 50.0% | 53.2% | -14.79 | -0.370 | +4.29 / -5.03 | 2 |
| control_random | 3455 | 47.8% | 48.9% | -479.46 | -0.139 | +2.92 / -2.94 | 15 |
| fade | 156 | 26.3% | 20.7% | +82.34 | +0.528 | +7.82 / -2.07 | 14 |
| fair_03 | 4008 | 39.8% | 39.0% | +172.84 | +0.043 | +4.81 / -3.11 | 14 |
| fair_10 | 3543 | 38.0% | 35.3% | +831.43 | +0.235 | +5.36 / -2.91 | 15 |
| fair_fav | 2608 | 68.8% | 67.0% | +371.38 | +0.142 | +3.03 / -6.22 | 6 |
| late_favorite | 887 | 88.3% | 87.7% | +34.88 | +0.039 | +1.20 / -8.71 | 3 |
| maker_fav | 779 | 71.2% | 87.3% | -1249.30 | -1.604 | +1.24 / -8.65 | 5 |
| momentum | 751 | 60.7% | 59.7% | +37.97 | +0.051 | +3.87 / -5.86 | 8 |
| pct_scalp | 2153 | 46.0% | n/a | -456.78 | -0.212 | +1.96 / -2.06 | 11 |
| scalp | 313 | 55.0% | n/a | +14.24 | +0.046 | +1.61 / -1.86 | 9 |
| ALL | 18693 | 50.3% | n/a | -655.24 | -0.035 | +3.31 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
