# BTC 5-min paper trading report

Updated: 2026-12-03 03:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 20.0% | 50.4% | -15.45 | -3.089 | +3.55 / -4.75 | 2 |
| fade | 22 | 13.6% | 20.9% | -16.65 | -0.757 | +8.10 / -2.16 | 8 |
| fair_03 | 265 | 42.6% | 39.0% | +86.44 | +0.326 | +4.82 / -3.01 | 12 |
| fair_10 | 233 | 35.6% | 32.2% | +71.17 | +0.305 | +5.75 / -2.71 | 14 |
| fair_fav | 50 | 64.0% | 67.9% | -21.52 | -0.430 | +2.87 / -6.29 | 4 |
| late_favorite | 68 | 91.2% | 87.4% | +24.26 | +0.357 | +1.24 / -8.82 | 1 |
| momentum | 22 | 72.7% | 59.8% | +27.45 | +1.248 | +3.73 / -5.38 | 2 |
| scalp | 13 | 46.2% | n/a | -1.20 | -0.092 | +2.12 / -1.99 | 5 |
| ALL | 678 | 46.6% | n/a | +154.51 | +0.228 | +4.09 / -3.14 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
