# BTC 5m paper trading report

Updated: 2026-12-05 17:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 474 | 49.2% | 50.5% | -77.03 | -0.163 | +2.76 / -2.99 | 11 |
| fade | 29 | 17.2% | 20.6% | -10.58 | -0.365 | +7.87 / -2.08 | 8 |
| fair_03 | 813 | 38.7% | 38.1% | +24.01 | +0.030 | +4.88 / -3.04 | 12 |
| fair_10 | 732 | 33.5% | 33.6% | -40.53 | -0.055 | +5.44 / -2.82 | 15 |
| fair_fav | 417 | 69.1% | 67.1% | +64.53 | +0.155 | +3.04 / -6.28 | 5 |
| late_favorite | 187 | 88.2% | 87.2% | +15.60 | +0.083 | +1.26 / -8.72 | 2 |
| maker_fav | 108 | 73.1% | 87.5% | -155.10 | -1.436 | +1.23 / -8.70 | 3 |
| momentum | 202 | 61.9% | 57.9% | +71.60 | +0.354 | +4.07 / -5.68 | 6 |
| pct_scalp | 314 | 46.5% | n/a | -61.92 | -0.197 | +2.00 / -2.10 | 7 |
| scalp | 67 | 49.3% | n/a | -6.60 | -0.099 | +1.60 / -1.75 | 5 |
| ALL | 3353 | 48.9% | n/a | -177.61 | -0.053 | +3.42 / -3.38 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
