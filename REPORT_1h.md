# BTC 1h paper trading report

Updated: 2026-12-10 16:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 126 | 50.8% | 52.5% | -25.90 | -0.206 | +3.45 / -3.98 | 5 |
| fair_03 | 137 | 48.2% | 45.0% | +37.72 | +0.275 | +4.92 / -4.04 | 14 |
| fair_10 | 122 | 36.9% | 46.7% | -124.99 | -1.024 | +4.27 / -4.12 | 12 |
| fair_fav | 131 | 64.1% | 63.0% | +9.09 | +0.069 | +3.54 / -6.13 | 8 |
| late_favorite | 69 | 82.6% | 85.9% | -24.61 | -0.357 | +1.35 / -8.47 | 2 |
| maker_fav | 91 | 76.9% | 84.8% | -72.00 | -0.791 | +1.50 / -8.42 | 3 |
| momentum | 86 | 51.2% | 60.8% | -87.11 | -1.013 | +3.84 / -6.10 | 6 |
| pct_scalp | 125 | 24.8% | n/a | -47.43 | -0.379 | +1.40 / -0.97 | 21 |
| scalp | 116 | 27.6% | n/a | -37.23 | -0.321 | +0.80 / -0.75 | 10 |
| ALL | 1003 | 49.2% | n/a | -372.46 | -0.371 | +2.95 / -3.58 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
