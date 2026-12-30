# BTC 5m paper trading report

Updated: 2026-12-30 15:20 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 53 | 49.1% | 52.5% | -21.13 | -0.399 | +4.51 / -5.12 | 3 |
| control_random | 5066 | 47.7% | 48.9% | -784.13 | -0.155 | +2.93 / -2.96 | 15 |
| fade | 231 | 24.7% | 20.7% | +84.40 | +0.365 | +7.83 / -2.08 | 17 |
| fair_03 | 5705 | 40.3% | 39.6% | +153.09 | +0.027 | +4.73 / -3.14 | 14 |
| fair_10 | 5049 | 38.6% | 35.9% | +1200.28 | +0.238 | +5.26 / -2.93 | 15 |
| fair_fav | 3811 | 69.5% | 67.0% | +800.26 | +0.210 | +3.04 / -6.23 | 6 |
| late_favorite | 1262 | 88.5% | 87.6% | +90.18 | +0.071 | +1.21 / -8.71 | 3 |
| maker_fav | 1101 | 71.8% | 87.3% | -1707.20 | -1.551 | +1.24 / -8.64 | 5 |
| momentum | 956 | 61.7% | 59.6% | +157.26 | +0.164 | +3.88 / -5.82 | 8 |
| pct_scalp | 3076 | 46.4% | n/a | -552.97 | -0.180 | +1.96 / -2.03 | 11 |
| scalp | 412 | 55.8% | n/a | +36.52 | +0.089 | +1.60 / -1.83 | 9 |
| ALL | 26722 | 50.7% | n/a | -543.45 | -0.020 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
