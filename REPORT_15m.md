# BTC 15m paper trading report

Updated: 2026-12-18 09:31 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 18 | 55.6% | 58.5% | -6.19 | -0.344 | +3.94 / -5.70 | 2 |
| control_random | 986 | 48.7% | 49.3% | -96.80 | -0.098 | +3.37 / -3.39 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1099 | 50.3% | 49.3% | +64.96 | +0.059 | +4.18 / -4.11 | 12 |
| fair_10 | 952 | 48.1% | 44.9% | +264.48 | +0.278 | +4.59 / -3.72 | 13 |
| fair_fav | 1003 | 68.2% | 65.1% | +268.96 | +0.268 | +3.28 / -6.19 | 4 |
| late_favorite | 425 | 86.8% | 87.0% | -18.56 | -0.044 | +1.26 / -8.64 | 3 |
| maker_fav | 507 | 80.5% | 86.4% | -300.60 | -0.593 | +1.34 / -8.56 | 3 |
| momentum | 600 | 65.7% | 62.4% | +166.89 | +0.278 | +3.66 / -6.19 | 4 |
| pct_scalp | 924 | 39.5% | n/a | -157.59 | -0.171 | +1.55 / -1.30 | 11 |
| scalp | 408 | 42.2% | n/a | -101.63 | -0.249 | +0.96 / -1.13 | 15 |
| ALL | 6924 | 56.2% | n/a | +79.65 | +0.012 | +2.95 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
