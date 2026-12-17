# BTC 5m paper trading report

Updated: 2026-12-17 10:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 57.7% | 52.0% | +13.50 | +0.519 | +4.48 / -4.88 | 2 |
| control_random | 2565 | 47.6% | 48.9% | -413.54 | -0.161 | +2.88 / -2.92 | 15 |
| fade | 104 | 26.0% | 21.0% | +47.94 | +0.461 | +7.84 / -2.13 | 10 |
| fair_03 | 3062 | 39.0% | 38.7% | -33.89 | -0.011 | +4.83 / -3.11 | 12 |
| fair_10 | 2693 | 36.8% | 34.9% | +390.50 | +0.145 | +5.40 / -2.91 | 15 |
| fair_fav | 1944 | 68.6% | 67.0% | +222.91 | +0.115 | +3.02 / -6.25 | 6 |
| late_favorite | 674 | 88.7% | 87.7% | +56.42 | +0.084 | +1.20 / -8.71 | 3 |
| maker_fav | 569 | 71.4% | 87.3% | -910.00 | -1.599 | +1.24 / -8.68 | 5 |
| momentum | 601 | 61.2% | 59.5% | +75.35 | +0.125 | +3.89 / -5.82 | 8 |
| pct_scalp | 1606 | 46.6% | n/a | -300.49 | -0.187 | +1.96 / -2.06 | 11 |
| scalp | 253 | 54.5% | n/a | +6.84 | +0.027 | +1.58 / -1.84 | 9 |
| ALL | 14097 | 49.9% | n/a | -844.46 | -0.060 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
