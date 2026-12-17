# BTC 5m paper trading report

Updated: 2026-12-17 16:20 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 27 | 55.6% | 52.2% | +7.75 | +0.287 | +4.48 / -4.95 | 2 |
| control_random | 2597 | 47.6% | 48.8% | -413.70 | -0.159 | +2.89 / -2.92 | 15 |
| fade | 105 | 25.7% | 20.9% | +46.71 | +0.445 | +7.84 / -2.12 | 10 |
| fair_03 | 3097 | 39.0% | 38.8% | -34.53 | -0.011 | +4.83 / -3.11 | 12 |
| fair_10 | 2723 | 36.8% | 34.9% | +409.70 | +0.150 | +5.40 / -2.91 | 15 |
| fair_fav | 1969 | 68.5% | 67.0% | +204.96 | +0.104 | +3.03 / -6.24 | 6 |
| late_favorite | 687 | 88.6% | 87.6% | +54.10 | +0.079 | +1.21 / -8.72 | 3 |
| maker_fav | 575 | 71.5% | 87.3% | -911.50 | -1.585 | +1.24 / -8.67 | 5 |
| momentum | 612 | 60.6% | 59.5% | +41.81 | +0.068 | +3.89 / -5.81 | 8 |
| pct_scalp | 1627 | 46.4% | n/a | -316.31 | -0.194 | +1.96 / -2.06 | 11 |
| scalp | 254 | 54.3% | n/a | +5.84 | +0.023 | +1.58 / -1.83 | 9 |
| ALL | 14273 | 49.9% | n/a | -905.17 | -0.063 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
