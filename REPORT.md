# BTC 5m paper trading report

Updated: 2026-12-07 20:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 54.5% | 51.1% | +3.26 | +0.296 | +4.32 / -4.53 | 2 |
| control_random | 863 | 47.5% | 49.1% | -166.04 | -0.192 | +2.82 / -2.92 | 12 |
| fade | 37 | 18.9% | 21.0% | -8.96 | -0.242 | +7.75 / -2.11 | 8 |
| fair_03 | 1265 | 38.8% | 38.1% | +44.06 | +0.035 | +4.87 / -3.03 | 12 |
| fair_10 | 1119 | 35.2% | 33.7% | +124.38 | +0.111 | +5.49 / -2.81 | 15 |
| fair_fav | 722 | 69.7% | 66.9% | +170.84 | +0.237 | +3.05 / -6.23 | 6 |
| late_favorite | 276 | 90.9% | 87.3% | +94.90 | +0.344 | +1.25 / -8.74 | 2 |
| maker_fav | 195 | 70.3% | 87.2% | -329.90 | -1.692 | +1.25 / -8.65 | 4 |
| momentum | 322 | 60.2% | 58.6% | +37.47 | +0.116 | +4.01 / -5.79 | 6 |
| pct_scalp | 594 | 47.1% | n/a | -97.37 | -0.164 | +1.98 / -2.07 | 7 |
| scalp | 119 | 48.7% | n/a | -21.29 | -0.179 | +1.56 / -1.84 | 9 |
| ALL | 5523 | 49.4% | n/a | -148.66 | -0.027 | +3.38 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
