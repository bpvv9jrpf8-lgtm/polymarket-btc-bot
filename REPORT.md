# BTC 5m paper trading report

Updated: 2026-12-05 00:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 42.9% | 53.4% | -7.74 | -1.106 | +3.75 / -4.75 | 2 |
| control_random | 331 | 50.8% | 51.7% | -41.79 | -0.126 | +2.79 / -3.13 | 7 |
| fade | 27 | 18.5% | 20.9% | -7.32 | -0.271 | +7.87 / -2.12 | 8 |
| fair_03 | 664 | 39.5% | 37.9% | +76.31 | +0.115 | +4.88 / -2.99 | 12 |
| fair_10 | 595 | 33.8% | 33.4% | +0.31 | +0.001 | +5.42 / -2.76 | 15 |
| fair_fav | 311 | 69.8% | 67.1% | +69.30 | +0.223 | +3.02 / -6.23 | 5 |
| late_favorite | 146 | 89.0% | 87.2% | +23.54 | +0.161 | +1.26 / -8.75 | 2 |
| maker_fav | 65 | 70.8% | 87.8% | -110.40 | -1.698 | +1.21 / -8.75 | 3 |
| momentum | 144 | 59.7% | 57.9% | +18.82 | +0.131 | +3.99 / -5.60 | 6 |
| pct_scalp | 211 | 47.4% | n/a | -32.58 | -0.154 | +1.98 / -2.08 | 7 |
| scalp | 50 | 48.0% | n/a | -10.84 | -0.217 | +1.52 / -1.82 | 5 |
| ALL | 2551 | 48.7% | n/a | -22.39 | -0.009 | +3.49 / -3.33 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
