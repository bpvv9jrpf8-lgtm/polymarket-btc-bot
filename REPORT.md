# BTC 5m paper trading report

Updated: 2026-12-07 14:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 54.5% | 51.1% | +3.26 | +0.296 | +4.32 / -4.53 | 2 |
| control_random | 825 | 48.2% | 49.5% | -127.60 | -0.155 | +2.80 / -2.91 | 12 |
| fade | 37 | 18.9% | 21.0% | -8.96 | -0.242 | +7.75 / -2.11 | 8 |
| fair_03 | 1223 | 38.3% | 37.9% | +5.25 | +0.004 | +4.88 / -3.03 | 12 |
| fair_10 | 1087 | 34.6% | 33.6% | +70.82 | +0.065 | +5.49 / -2.81 | 15 |
| fair_fav | 692 | 69.8% | 66.9% | +170.35 | +0.246 | +3.06 / -6.25 | 6 |
| late_favorite | 266 | 91.4% | 87.3% | +101.05 | +0.380 | +1.24 / -8.74 | 2 |
| maker_fav | 186 | 69.9% | 87.2% | -322.00 | -1.731 | +1.25 / -8.65 | 4 |
| momentum | 309 | 59.9% | 58.6% | +24.21 | +0.078 | +4.02 / -5.80 | 6 |
| pct_scalp | 567 | 47.4% | n/a | -82.70 | -0.146 | +1.97 / -2.06 | 7 |
| scalp | 114 | 48.2% | n/a | -21.53 | -0.189 | +1.57 / -1.83 | 9 |
| ALL | 5317 | 49.3% | n/a | -187.86 | -0.035 | +3.38 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
