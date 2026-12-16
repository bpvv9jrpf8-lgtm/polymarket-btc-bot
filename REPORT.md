# BTC 5m paper trading report

Updated: 2026-12-16 17:20 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 57.7% | 52.0% | +13.50 | +0.519 | +4.48 / -4.88 | 2 |
| control_random | 2418 | 47.9% | 49.1% | -376.93 | -0.156 | +2.87 / -2.93 | 15 |
| fade | 97 | 26.8% | 21.2% | +51.36 | +0.529 | +7.82 / -2.14 | 10 |
| fair_03 | 2906 | 38.8% | 38.8% | -97.00 | -0.033 | +4.82 / -3.11 | 12 |
| fair_10 | 2557 | 36.8% | 35.1% | +346.90 | +0.136 | +5.38 / -2.92 | 15 |
| fair_fav | 1839 | 68.6% | 67.0% | +210.08 | +0.114 | +3.03 / -6.24 | 6 |
| late_favorite | 634 | 89.1% | 87.6% | +80.86 | +0.128 | +1.21 / -8.72 | 3 |
| maker_fav | 535 | 71.6% | 87.4% | -843.70 | -1.577 | +1.24 / -8.67 | 5 |
| momentum | 574 | 61.1% | 59.3% | +76.64 | +0.134 | +3.90 / -5.80 | 8 |
| pct_scalp | 1518 | 46.6% | n/a | -278.91 | -0.184 | +1.96 / -2.06 | 11 |
| scalp | 239 | 54.4% | n/a | +7.65 | +0.032 | +1.57 / -1.80 | 9 |
| ALL | 13343 | 50.0% | n/a | -809.56 | -0.061 | +3.30 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
