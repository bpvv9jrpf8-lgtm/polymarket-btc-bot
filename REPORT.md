# BTC 5m paper trading report

Updated: 2027-01-01 08:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 57 | 52.6% | 52.8% | -3.54 | -0.062 | +4.49 / -5.12 | 3 |
| control_random | 5391 | 47.8% | 49.0% | -820.61 | -0.152 | +2.93 / -2.97 | 15 |
| fade | 253 | 24.5% | 20.7% | +88.46 | +0.350 | +7.84 / -2.08 | 17 |
| fair_03 | 6064 | 40.3% | 39.6% | +196.36 | +0.032 | +4.72 / -3.14 | 14 |
| fair_10 | 5377 | 38.7% | 35.9% | +1259.57 | +0.234 | +5.25 / -2.93 | 15 |
| fair_fav | 4065 | 69.5% | 66.9% | +866.95 | +0.213 | +3.04 / -6.23 | 6 |
| late_favorite | 1335 | 88.3% | 87.6% | +71.22 | +0.053 | +1.21 / -8.71 | 3 |
| maker_fav | 1170 | 72.0% | 87.2% | -1787.30 | -1.528 | +1.24 / -8.64 | 5 |
| momentum | 1010 | 62.2% | 59.5% | +224.74 | +0.223 | +3.89 / -5.81 | 8 |
| pct_scalp | 3277 | 46.3% | n/a | -599.49 | -0.183 | +1.96 / -2.03 | 11 |
| scalp | 437 | 56.8% | n/a | +52.25 | +0.120 | +1.58 / -1.80 | 9 |
| ALL | 28436 | 50.7% | n/a | -451.39 | -0.016 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
