# BTC 5m paper trading report

Updated: 2026-12-24 15:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 3956 | 47.7% | 48.8% | -571.58 | -0.144 | +2.91 / -2.92 | 15 |
| fade | 177 | 26.0% | 20.8% | +86.20 | +0.487 | +7.81 / -2.08 | 17 |
| fair_03 | 4531 | 40.3% | 39.3% | +257.03 | +0.057 | +4.76 / -3.11 | 14 |
| fair_10 | 4009 | 38.6% | 35.5% | +1082.54 | +0.270 | +5.31 / -2.89 | 15 |
| fair_fav | 2993 | 69.8% | 67.1% | +678.52 | +0.227 | +3.03 / -6.23 | 6 |
| late_favorite | 1003 | 88.7% | 87.5% | +96.43 | +0.096 | +1.21 / -8.70 | 3 |
| maker_fav | 872 | 72.1% | 87.3% | -1321.30 | -1.515 | +1.24 / -8.65 | 5 |
| momentum | 834 | 61.0% | 59.8% | +65.96 | +0.079 | +3.87 / -5.86 | 8 |
| pct_scalp | 2440 | 46.3% | n/a | -464.61 | -0.190 | +1.96 / -2.04 | 11 |
| scalp | 343 | 54.5% | n/a | +15.61 | +0.046 | +1.62 / -1.84 | 9 |
| ALL | 21203 | 50.7% | n/a | -82.75 | -0.004 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
