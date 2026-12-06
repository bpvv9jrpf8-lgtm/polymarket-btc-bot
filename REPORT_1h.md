# BTC 1h paper trading report

Updated: 2026-12-06 04:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 47 | 51.1% | 53.9% | -15.25 | -0.324 | +3.43 / -4.24 | 3 |
| fair_03 | 51 | 45.1% | 40.5% | +21.04 | +0.412 | +5.35 / -3.65 | 5 |
| fair_10 | 45 | 37.8% | 44.8% | -33.33 | -0.741 | +4.05 / -3.65 | 7 |
| fair_fav | 48 | 66.7% | 63.5% | +13.09 | +0.273 | +3.61 / -6.40 | 3 |
| late_favorite | 26 | 80.8% | 86.1% | -14.54 | -0.559 | +1.32 / -8.47 | 2 |
| maker_fav | 33 | 78.8% | 85.5% | -22.30 | -0.676 | +1.43 / -8.50 | 2 |
| momentum | 28 | 57.1% | 61.7% | -14.26 | -0.509 | +3.68 / -6.10 | 2 |
| pct_scalp | 48 | 29.2% | n/a | -13.15 | -0.274 | +1.40 / -0.96 | 9 |
| scalp | 42 | 26.2% | n/a | -15.92 | -0.379 | +0.87 / -0.82 | 7 |
| ALL | 368 | 50.0% | n/a | -94.60 | -0.257 | +2.95 / -3.46 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
