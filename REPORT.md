# BTC 5m paper trading report

Updated: 2026-12-08 18:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 13 | 61.5% | 50.8% | +13.26 | +1.020 | +4.49 / -4.53 | 2 |
| control_random | 1063 | 47.6% | 49.2% | -198.47 | -0.187 | +2.83 / -2.93 | 12 |
| fade | 41 | 19.5% | 21.3% | -8.62 | -0.210 | +7.74 / -2.14 | 8 |
| fair_03 | 1467 | 38.8% | 37.9% | +78.79 | +0.054 | +4.93 / -3.03 | 12 |
| fair_10 | 1300 | 36.2% | 33.8% | +250.39 | +0.193 | +5.48 / -2.80 | 15 |
| fair_fav | 856 | 69.2% | 66.7% | +170.91 | +0.200 | +3.05 / -6.19 | 6 |
| late_favorite | 323 | 91.6% | 87.3% | +131.36 | +0.407 | +1.24 / -8.74 | 2 |
| maker_fav | 231 | 71.9% | 87.2% | -354.60 | -1.535 | +1.25 / -8.65 | 4 |
| momentum | 365 | 59.7% | 58.8% | +15.89 | +0.044 | +3.97 / -5.78 | 6 |
| pct_scalp | 715 | 46.4% | n/a | -130.69 | -0.183 | +1.98 / -2.05 | 11 |
| scalp | 143 | 49.7% | n/a | -15.11 | -0.106 | +1.60 / -1.79 | 9 |
| ALL | 6517 | 49.7% | n/a | -46.89 | -0.007 | +3.38 / -3.34 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
