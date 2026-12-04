# BTC 1h paper trading report

Updated: 2026-12-04 01:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 6 | 66.7% | 49.3% | +10.14 | +1.690 | +4.81 / -4.55 | 2 |
| fair_03 | 9 | 44.4% | 31.3% | +11.43 | +1.270 | +6.38 / -2.82 | 2 |
| fair_10 | 9 | 22.2% | 45.0% | -20.88 | -2.321 | +4.20 / -4.18 | 7 |
| fair_fav | 9 | 66.7% | 65.2% | +0.90 | +0.100 | +3.54 / -6.78 | 1 |
| late_favorite | 3 | 66.7% | 81.7% | -4.59 | -1.531 | +1.77 / -8.13 | 1 |
| maker_fav | 5 | 60.0% | 87.2% | -13.60 | -2.720 | +1.00 / -8.30 | 1 |
| momentum | 4 | 50.0% | 61.5% | -4.80 | -1.199 | +3.60 / -6.00 | 1 |
| pct_scalp | 9 | 22.2% | n/a | -2.66 | -0.295 | +1.52 / -0.81 | 4 |
| scalp | 8 | 12.5% | n/a | -4.55 | -0.569 | +1.70 / -0.89 | 4 |
| ALL | 62 | 41.9% | n/a | -28.61 | -0.461 | +3.57 / -3.37 | 5 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
