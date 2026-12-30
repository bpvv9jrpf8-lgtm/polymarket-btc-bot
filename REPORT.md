# BTC 5m paper trading report

Updated: 2026-12-30 21:10 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 53 | 49.1% | 52.5% | -21.13 | -0.399 | +4.51 / -5.12 | 3 |
| control_random | 5115 | 47.6% | 48.9% | -852.64 | -0.167 | +2.92 / -2.97 | 15 |
| fade | 235 | 24.7% | 20.7% | +86.47 | +0.368 | +7.83 / -2.08 | 17 |
| fair_03 | 5759 | 40.2% | 39.6% | +105.67 | +0.018 | +4.72 / -3.14 | 14 |
| fair_10 | 5099 | 38.6% | 35.9% | +1168.80 | +0.229 | +5.26 / -2.93 | 15 |
| fair_fav | 3853 | 69.5% | 67.0% | +801.08 | +0.208 | +3.04 / -6.23 | 6 |
| late_favorite | 1278 | 88.6% | 87.6% | +98.44 | +0.077 | +1.21 / -8.71 | 3 |
| maker_fav | 1113 | 71.9% | 87.3% | -1711.40 | -1.538 | +1.24 / -8.64 | 5 |
| momentum | 964 | 61.7% | 59.6% | +160.47 | +0.166 | +3.88 / -5.83 | 8 |
| pct_scalp | 3106 | 46.4% | n/a | -557.28 | -0.179 | +1.96 / -2.03 | 11 |
| scalp | 414 | 56.0% | n/a | +38.65 | +0.093 | +1.60 / -1.83 | 9 |
| ALL | 26989 | 50.7% | n/a | -682.87 | -0.025 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
