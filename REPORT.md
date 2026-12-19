# BTC 5m paper trading report

Updated: 2026-12-19 20:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 3020 | 47.8% | 49.0% | -445.52 | -0.148 | +2.88 / -2.93 | 15 |
| fade | 136 | 27.9% | 20.8% | +92.18 | +0.678 | +7.80 / -2.08 | 10 |
| fair_03 | 3545 | 39.3% | 38.7% | +48.31 | +0.014 | +4.82 / -3.09 | 14 |
| fair_10 | 3128 | 37.2% | 35.0% | +573.87 | +0.183 | +5.38 / -2.89 | 15 |
| fair_fav | 2272 | 69.1% | 67.1% | +364.16 | +0.160 | +3.02 / -6.23 | 6 |
| late_favorite | 789 | 88.7% | 87.7% | +65.07 | +0.082 | +1.20 / -8.73 | 3 |
| maker_fav | 685 | 70.9% | 87.3% | -1120.40 | -1.636 | +1.24 / -8.65 | 5 |
| momentum | 690 | 60.6% | 59.7% | +24.78 | +0.036 | +3.88 / -5.87 | 8 |
| pct_scalp | 1887 | 46.2% | n/a | -378.38 | -0.201 | +1.97 / -2.06 | 11 |
| scalp | 289 | 54.0% | n/a | +0.01 | +0.000 | +1.58 / -1.86 | 9 |
| ALL | 16475 | 50.1% | n/a | -778.91 | -0.047 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
