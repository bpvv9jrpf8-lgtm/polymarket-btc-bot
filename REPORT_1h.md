# BTC 1h paper trading report

Updated: 2026-12-04 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 20 | 45.0% | 53.1% | -16.98 | -0.849 | +4.10 / -4.90 | 3 |
| fair_03 | 23 | 43.5% | 39.8% | +7.46 | +0.324 | +5.50 / -3.66 | 4 |
| fair_10 | 21 | 47.6% | 47.1% | +0.06 | +0.003 | +4.55 / -4.13 | 7 |
| fair_fav | 23 | 65.2% | 64.7% | +0.26 | +0.012 | +3.48 / -6.48 | 2 |
| late_favorite | 11 | 63.6% | 86.5% | -25.36 | -2.306 | +1.19 / -8.43 | 2 |
| maker_fav | 13 | 61.5% | 85.7% | -31.40 | -2.415 | +1.27 / -8.32 | 2 |
| momentum | 13 | 53.8% | 60.8% | -9.64 | -0.742 | +3.78 / -6.02 | 2 |
| pct_scalp | 23 | 26.1% | n/a | -7.50 | -0.326 | +1.38 / -0.93 | 9 |
| scalp | 20 | 15.0% | n/a | -9.33 | -0.466 | +1.20 / -0.76 | 7 |
| ALL | 167 | 44.9% | n/a | -92.43 | -0.553 | +3.29 / -3.68 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
