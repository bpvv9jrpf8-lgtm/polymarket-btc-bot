# BTC 5m paper trading report

Updated: 2026-12-16 23:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 57.7% | 52.0% | +13.50 | +0.519 | +4.48 / -4.88 | 2 |
| control_random | 2471 | 47.7% | 49.0% | -413.71 | -0.167 | +2.87 / -2.94 | 15 |
| fade | 99 | 26.3% | 21.2% | +46.99 | +0.475 | +7.82 / -2.14 | 10 |
| fair_03 | 2960 | 39.0% | 38.8% | -49.28 | -0.017 | +4.83 / -3.12 | 12 |
| fair_10 | 2606 | 36.9% | 35.1% | +378.07 | +0.145 | +5.38 / -2.92 | 15 |
| fair_fav | 1878 | 68.5% | 67.0% | +206.98 | +0.110 | +3.03 / -6.25 | 6 |
| late_favorite | 646 | 89.0% | 87.6% | +74.51 | +0.115 | +1.21 / -8.72 | 3 |
| maker_fav | 546 | 71.4% | 87.3% | -868.40 | -1.590 | +1.24 / -8.67 | 5 |
| momentum | 586 | 61.3% | 59.4% | +80.26 | +0.137 | +3.90 / -5.81 | 8 |
| pct_scalp | 1553 | 46.6% | n/a | -294.80 | -0.190 | +1.96 / -2.06 | 11 |
| scalp | 242 | 54.1% | n/a | +4.55 | +0.019 | +1.57 / -1.81 | 9 |
| ALL | 13613 | 50.0% | n/a | -821.33 | -0.060 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
