# BTC 5m paper trading report

Updated: 2026-12-06 15:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 655 | 48.5% | 49.4% | -75.78 | -0.116 | +2.87 / -2.93 | 12 |
| fade | 35 | 17.1% | 20.8% | -13.99 | -0.400 | +7.78 / -2.09 | 8 |
| fair_03 | 1021 | 38.1% | 37.9% | -16.39 | -0.016 | +4.90 / -3.04 | 12 |
| fair_10 | 917 | 33.6% | 33.4% | -17.84 | -0.019 | +5.50 / -2.81 | 15 |
| fair_fav | 555 | 69.4% | 66.9% | +115.39 | +0.208 | +3.07 / -6.27 | 6 |
| late_favorite | 227 | 89.9% | 87.2% | +55.68 | +0.245 | +1.26 / -8.74 | 2 |
| maker_fav | 138 | 72.5% | 87.3% | -204.20 | -1.480 | +1.26 / -8.68 | 4 |
| momentum | 262 | 61.1% | 58.3% | +59.59 | +0.227 | +4.04 / -5.76 | 6 |
| pct_scalp | 438 | 47.0% | n/a | -60.75 | -0.139 | +2.04 / -2.08 | 7 |
| scalp | 90 | 52.2% | n/a | -3.36 | -0.037 | +1.51 / -1.73 | 5 |
| ALL | 4348 | 48.9% | n/a | -163.23 | -0.038 | +3.42 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
