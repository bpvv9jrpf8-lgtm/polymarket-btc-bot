# BTC 5m paper trading report

Updated: 2026-12-19 14:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 2971 | 47.8% | 49.0% | -438.34 | -0.148 | +2.87 / -2.92 | 15 |
| fade | 125 | 26.4% | 20.7% | +66.56 | +0.532 | +7.84 / -2.09 | 10 |
| fair_03 | 3508 | 39.2% | 38.7% | +11.94 | +0.003 | +4.82 / -3.10 | 14 |
| fair_10 | 3095 | 37.1% | 35.0% | +551.27 | +0.178 | +5.38 / -2.89 | 15 |
| fair_fav | 2250 | 69.1% | 67.1% | +350.94 | +0.156 | +3.02 / -6.23 | 6 |
| late_favorite | 781 | 89.0% | 87.7% | +85.94 | +0.110 | +1.20 / -8.72 | 3 |
| maker_fav | 671 | 71.1% | 87.3% | -1086.70 | -1.620 | +1.24 / -8.65 | 5 |
| momentum | 687 | 60.7% | 59.8% | +31.73 | +0.046 | +3.88 / -5.87 | 8 |
| pct_scalp | 1857 | 46.2% | n/a | -365.26 | -0.197 | +1.97 / -2.06 | 11 |
| scalp | 287 | 54.0% | n/a | +1.17 | +0.004 | +1.58 / -1.85 | 9 |
| ALL | 16266 | 50.1% | n/a | -793.73 | -0.049 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
