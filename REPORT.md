# BTC 5m paper trading report

Updated: 2026-12-09 23:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 15 | 60.0% | 51.9% | +11.45 | +0.764 | +4.45 / -4.77 | 2 |
| control_random | 1257 | 48.4% | 49.7% | -205.03 | -0.163 | +2.80 / -2.94 | 12 |
| fade | 42 | 19.0% | 21.1% | -10.14 | -0.241 | +7.74 / -2.12 | 8 |
| fair_03 | 1668 | 38.5% | 38.0% | +27.93 | +0.017 | +4.91 / -3.05 | 12 |
| fair_10 | 1467 | 36.3% | 34.0% | +278.54 | +0.190 | +5.46 / -2.82 | 15 |
| fair_fav | 992 | 69.3% | 67.0% | +179.44 | +0.181 | +3.03 / -6.24 | 6 |
| late_favorite | 371 | 90.8% | 87.4% | +119.69 | +0.323 | +1.24 / -8.76 | 3 |
| maker_fav | 277 | 70.8% | 87.2% | -455.00 | -1.643 | +1.25 / -8.65 | 4 |
| momentum | 396 | 60.6% | 59.0% | +42.69 | +0.108 | +3.96 / -5.82 | 6 |
| pct_scalp | 813 | 46.4% | n/a | -149.22 | -0.184 | +1.98 / -2.05 | 11 |
| scalp | 158 | 50.6% | n/a | -7.30 | -0.046 | +1.60 / -1.74 | 9 |
| ALL | 7456 | 49.9% | n/a | -166.94 | -0.022 | +3.35 / -3.37 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
