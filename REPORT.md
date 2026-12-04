# BTC 5m paper trading report

Updated: 2026-12-04 18:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 6 | 33.3% | 51.7% | -11.30 | -1.883 | +3.85 / -4.75 | 2 |
| control_random | 280 | 50.0% | 52.0% | -63.69 | -0.227 | +2.69 / -3.15 | 7 |
| fade | 27 | 18.5% | 20.9% | -7.32 | -0.271 | +7.87 / -2.12 | 8 |
| fair_03 | 603 | 38.6% | 37.7% | +31.60 | +0.052 | +4.92 / -3.02 | 12 |
| fair_10 | 542 | 32.3% | 33.0% | -59.61 | -0.110 | +5.50 / -2.79 | 15 |
| fair_fav | 268 | 67.9% | 67.1% | +9.65 | +0.036 | +2.98 / -6.20 | 5 |
| late_favorite | 132 | 88.6% | 87.4% | +13.60 | +0.103 | +1.24 / -8.78 | 2 |
| maker_fav | 57 | 71.9% | 88.2% | -92.60 | -1.625 | +1.17 / -8.79 | 3 |
| momentum | 123 | 59.3% | 59.3% | -5.06 | -0.041 | +3.89 / -5.78 | 6 |
| pct_scalp | 174 | 48.9% | n/a | -24.74 | -0.142 | +1.93 / -2.12 | 7 |
| scalp | 42 | 45.2% | n/a | -13.80 | -0.329 | +1.51 / -1.85 | 5 |
| ALL | 2254 | 47.6% | n/a | -223.27 | -0.099 | +3.50 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
