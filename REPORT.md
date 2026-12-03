# BTC 5m paper trading report

Updated: 2026-12-03 13:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 20.0% | 50.4% | -15.45 | -3.089 | +3.55 / -4.75 | 2 |
| control_random | 34 | 47.1% | 49.9% | -10.65 | -0.313 | +2.27 / -2.61 | 4 |
| fade | 23 | 13.0% | 20.4% | -17.77 | -0.773 | +8.10 / -2.10 | 8 |
| fair_03 | 339 | 40.4% | 37.8% | +74.99 | +0.221 | +4.96 / -2.99 | 12 |
| fair_10 | 304 | 33.9% | 32.8% | +22.23 | +0.073 | +5.63 / -2.77 | 15 |
| fair_fav | 91 | 64.8% | 67.8% | -30.69 | -0.337 | +2.87 / -6.24 | 4 |
| late_favorite | 82 | 89.0% | 87.5% | +10.55 | +0.129 | +1.24 / -8.92 | 2 |
| maker_fav | 5 | 80.0% | 86.6% | -3.30 | -0.660 | +1.32 / -8.60 | 1 |
| momentum | 41 | 68.3% | 59.8% | +32.82 | +0.801 | +3.75 / -5.56 | 2 |
| pct_scalp | 21 | 38.1% | n/a | -11.95 | -0.569 | +1.68 / -1.95 | 4 |
| scalp | 18 | 38.9% | n/a | -8.06 | -0.448 | +2.08 / -2.06 | 5 |
| ALL | 963 | 45.6% | n/a | +42.74 | +0.044 | +3.92 / -3.20 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
