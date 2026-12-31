# BTC 5m paper trading report

Updated: 2026-12-31 03:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 54 | 50.0% | 52.4% | -15.79 | -0.292 | +4.54 / -5.12 | 3 |
| control_random | 5159 | 47.7% | 49.1% | -849.70 | -0.165 | +2.91 / -2.97 | 15 |
| fade | 236 | 25.0% | 20.7% | +94.24 | +0.399 | +7.83 / -2.08 | 17 |
| fair_03 | 5810 | 40.3% | 39.6% | +159.05 | +0.027 | +4.72 / -3.14 | 14 |
| fair_10 | 5143 | 38.6% | 35.9% | +1197.30 | +0.233 | +5.26 / -2.93 | 15 |
| fair_fav | 3886 | 69.6% | 67.0% | +829.36 | +0.213 | +3.03 / -6.23 | 6 |
| late_favorite | 1283 | 88.6% | 87.6% | +104.33 | +0.081 | +1.21 / -8.71 | 3 |
| maker_fav | 1121 | 72.0% | 87.3% | -1711.20 | -1.526 | +1.24 / -8.64 | 5 |
| momentum | 978 | 61.9% | 59.5% | +187.09 | +0.191 | +3.90 / -5.82 | 8 |
| pct_scalp | 3131 | 46.3% | n/a | -574.91 | -0.184 | +1.96 / -2.03 | 11 |
| scalp | 417 | 56.1% | n/a | +40.88 | +0.098 | +1.60 / -1.82 | 9 |
| ALL | 27218 | 50.7% | n/a | -539.34 | -0.020 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
