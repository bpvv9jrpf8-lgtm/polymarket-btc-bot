# BTC 5m paper trading report

Updated: 2026-12-21 06:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 37 | 51.4% | 53.2% | -8.54 | -0.231 | +4.32 / -5.03 | 2 |
| control_random | 3315 | 47.9% | 48.9% | -438.33 | -0.132 | +2.93 / -2.94 | 15 |
| fade | 153 | 26.8% | 20.8% | +87.32 | +0.571 | +7.82 / -2.08 | 11 |
| fair_03 | 3860 | 39.8% | 39.1% | +121.66 | +0.032 | +4.80 / -3.12 | 14 |
| fair_10 | 3412 | 37.7% | 35.3% | +695.77 | +0.204 | +5.36 / -2.91 | 15 |
| fair_fav | 2509 | 68.9% | 67.0% | +350.39 | +0.140 | +3.02 / -6.23 | 6 |
| late_favorite | 852 | 88.6% | 87.6% | +66.00 | +0.077 | +1.21 / -8.71 | 3 |
| maker_fav | 748 | 71.4% | 87.3% | -1186.90 | -1.587 | +1.24 / -8.65 | 5 |
| momentum | 734 | 60.4% | 59.6% | +16.89 | +0.023 | +3.88 / -5.85 | 8 |
| pct_scalp | 2073 | 45.9% | n/a | -441.76 | -0.213 | +1.97 / -2.06 | 11 |
| scalp | 301 | 53.8% | n/a | +3.86 | +0.013 | +1.61 / -1.85 | 9 |
| ALL | 17994 | 50.3% | n/a | -733.66 | -0.041 | +3.31 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
