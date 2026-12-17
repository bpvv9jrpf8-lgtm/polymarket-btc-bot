# BTC 5m paper trading report

Updated: 2026-12-17 04:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 57.7% | 52.0% | +13.50 | +0.519 | +4.48 / -4.88 | 2 |
| control_random | 2517 | 47.8% | 49.1% | -418.73 | -0.166 | +2.88 / -2.95 | 15 |
| fade | 102 | 26.5% | 21.0% | +51.90 | +0.509 | +7.84 / -2.13 | 10 |
| fair_03 | 3013 | 39.0% | 38.9% | -64.98 | -0.022 | +4.82 / -3.12 | 12 |
| fair_10 | 2651 | 36.9% | 35.1% | +364.97 | +0.138 | +5.38 / -2.92 | 15 |
| fair_fav | 1918 | 68.5% | 67.0% | +205.65 | +0.107 | +3.03 / -6.25 | 6 |
| late_favorite | 661 | 88.8% | 87.6% | +63.86 | +0.097 | +1.21 / -8.72 | 3 |
| maker_fav | 559 | 71.6% | 87.4% | -883.20 | -1.580 | +1.24 / -8.67 | 5 |
| momentum | 596 | 61.2% | 59.4% | +78.78 | +0.132 | +3.89 / -5.81 | 8 |
| pct_scalp | 1585 | 46.7% | n/a | -287.95 | -0.182 | +1.96 / -2.06 | 11 |
| scalp | 250 | 54.8% | n/a | +11.19 | +0.045 | +1.58 / -1.82 | 9 |
| ALL | 13878 | 50.0% | n/a | -865.01 | -0.062 | +3.31 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
