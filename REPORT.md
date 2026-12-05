# BTC 5m paper trading report

Updated: 2026-12-05 22:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 518 | 48.8% | 50.1% | -83.19 | -0.161 | +2.83 / -3.01 | 11 |
| fade | 31 | 16.1% | 20.8% | -15.55 | -0.502 | +7.87 / -2.11 | 8 |
| fair_03 | 865 | 38.2% | 37.8% | -5.73 | -0.007 | +4.93 / -3.05 | 12 |
| fair_10 | 777 | 33.1% | 33.5% | -59.84 | -0.077 | +5.49 / -2.83 | 15 |
| fair_fav | 452 | 69.2% | 66.9% | +87.76 | +0.194 | +3.06 / -6.25 | 5 |
| late_favorite | 195 | 88.7% | 87.1% | +26.11 | +0.134 | +1.26 / -8.72 | 2 |
| maker_fav | 117 | 72.6% | 87.3% | -171.80 | -1.468 | +1.25 / -8.68 | 3 |
| momentum | 217 | 60.8% | 57.9% | +52.07 | +0.240 | +4.06 / -5.69 | 6 |
| pct_scalp | 345 | 47.2% | n/a | -43.69 | -0.127 | +2.02 / -2.05 | 7 |
| scalp | 73 | 52.1% | n/a | -1.68 | -0.023 | +1.61 / -1.80 | 5 |
| ALL | 3600 | 48.7% | n/a | -217.15 | -0.060 | +3.43 / -3.38 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
