# BTC 5m paper trading report

Updated: 2027-01-02 01:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 57 | 52.6% | 52.8% | -3.54 | -0.062 | +4.49 / -5.12 | 3 |
| control_random | 5535 | 47.7% | 48.9% | -881.94 | -0.159 | +2.92 / -2.97 | 15 |
| fade | 272 | 23.9% | 20.6% | +80.34 | +0.295 | +7.84 / -2.07 | 17 |
| fair_03 | 6208 | 40.3% | 39.5% | +206.23 | +0.033 | +4.74 / -3.14 | 14 |
| fair_10 | 5512 | 38.6% | 35.9% | +1252.92 | +0.227 | +5.26 / -2.93 | 15 |
| fair_fav | 4151 | 69.3% | 66.8% | +847.11 | +0.204 | +3.05 / -6.23 | 6 |
| late_favorite | 1356 | 88.4% | 87.6% | +85.96 | +0.063 | +1.21 / -8.71 | 3 |
| maker_fav | 1195 | 71.7% | 87.3% | -1856.50 | -1.554 | +1.24 / -8.64 | 5 |
| momentum | 1023 | 62.1% | 59.4% | +226.50 | +0.221 | +3.90 / -5.80 | 8 |
| pct_scalp | 3355 | 46.4% | n/a | -582.25 | -0.174 | +1.96 / -2.02 | 11 |
| scalp | 447 | 56.6% | n/a | +51.88 | +0.116 | +1.59 / -1.80 | 9 |
| ALL | 29111 | 50.6% | n/a | -573.28 | -0.020 | +3.30 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
