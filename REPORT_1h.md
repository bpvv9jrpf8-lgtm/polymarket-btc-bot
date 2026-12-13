# BTC 1h paper trading report

Updated: 2026-12-13 01:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 170 | 50.0% | 53.0% | -56.67 | -0.333 | +3.22 / -3.89 | 5 |
| fair_03 | 184 | 46.7% | 46.8% | -9.92 | -0.054 | +4.70 / -4.22 | 14 |
| fair_10 | 162 | 39.5% | 46.5% | -120.81 | -0.746 | +4.26 / -4.01 | 12 |
| fair_fav | 176 | 64.2% | 63.1% | +11.89 | +0.068 | +3.55 / -6.18 | 8 |
| late_favorite | 94 | 86.2% | 86.1% | -1.41 | -0.015 | +1.34 / -8.45 | 2 |
| maker_fav | 122 | 81.1% | 85.0% | -47.60 | -0.390 | +1.48 / -8.43 | 3 |
| momentum | 120 | 55.0% | 61.1% | -79.26 | -0.661 | +3.81 / -6.13 | 6 |
| pct_scalp | 168 | 25.6% | n/a | -62.06 | -0.369 | +1.37 / -0.97 | 21 |
| scalp | 150 | 28.7% | n/a | -45.98 | -0.307 | +0.75 / -0.73 | 10 |
| ALL | 1347 | 50.6% | n/a | -408.07 | -0.303 | +2.87 / -3.55 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
