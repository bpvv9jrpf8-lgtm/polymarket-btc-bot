# BTC 5m paper trading report

Updated: 2026-12-13 06:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 19 | 57.9% | 51.5% | +11.16 | +0.588 | +4.42 / -4.69 | 2 |
| control_random | 1886 | 46.5% | 48.5% | -442.26 | -0.234 | +2.85 / -2.92 | 15 |
| fade | 74 | 23.0% | 21.1% | +11.56 | +0.156 | +7.78 / -2.12 | 10 |
| fair_03 | 2345 | 39.1% | 38.8% | -9.84 | -0.004 | +4.82 / -3.11 | 12 |
| fair_10 | 2058 | 37.4% | 35.0% | +418.54 | +0.203 | +5.37 / -2.89 | 15 |
| fair_fav | 1464 | 69.5% | 67.2% | +285.64 | +0.195 | +3.02 / -6.26 | 6 |
| late_favorite | 516 | 90.9% | 87.6% | +160.15 | +0.310 | +1.22 / -8.80 | 3 |
| maker_fav | 427 | 73.1% | 87.3% | -608.90 | -1.426 | +1.24 / -8.65 | 5 |
| momentum | 488 | 61.9% | 59.1% | +110.20 | +0.226 | +3.92 / -5.77 | 6 |
| pct_scalp | 1209 | 47.0% | n/a | -207.04 | -0.171 | +1.97 / -2.06 | 11 |
| scalp | 201 | 55.7% | n/a | +25.36 | +0.126 | +1.61 / -1.74 | 9 |
| ALL | 10687 | 50.3% | n/a | -245.42 | -0.023 | +3.31 / -3.39 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
