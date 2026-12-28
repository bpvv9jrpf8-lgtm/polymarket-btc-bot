# BTC 5m paper trading report

Updated: 2026-12-28 11:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4662 | 47.8% | 49.0% | -690.56 | -0.148 | +2.91 / -2.95 | 15 |
| fade | 210 | 25.7% | 20.6% | +99.43 | +0.473 | +7.82 / -2.07 | 17 |
| fair_03 | 5270 | 40.5% | 39.6% | +244.84 | +0.046 | +4.73 / -3.14 | 14 |
| fair_10 | 4665 | 38.7% | 35.9% | +1150.02 | +0.247 | +5.27 / -2.93 | 15 |
| fair_fav | 3509 | 69.5% | 67.0% | +724.78 | +0.207 | +3.04 / -6.24 | 6 |
| late_favorite | 1171 | 89.0% | 87.6% | +139.51 | +0.119 | +1.21 / -8.72 | 3 |
| maker_fav | 1012 | 71.8% | 87.2% | -1557.50 | -1.539 | +1.25 / -8.64 | 5 |
| momentum | 909 | 61.4% | 59.7% | +105.72 | +0.116 | +3.86 / -5.84 | 8 |
| pct_scalp | 2854 | 46.5% | n/a | -512.81 | -0.180 | +1.96 / -2.04 | 11 |
| scalp | 388 | 55.2% | n/a | +26.89 | +0.069 | +1.60 / -1.81 | 9 |
| ALL | 24701 | 50.8% | n/a | -279.32 | -0.011 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
