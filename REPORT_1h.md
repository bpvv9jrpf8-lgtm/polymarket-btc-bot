# BTC 1h paper trading report

Updated: 2026-12-04 12:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 15 | 40.0% | 54.4% | -22.23 | -1.482 | +4.23 / -5.29 | 3 |
| fair_03 | 18 | 50.0% | 37.3% | +22.10 | +1.228 | +5.65 / -3.20 | 4 |
| fair_10 | 16 | 43.8% | 44.4% | -1.81 | -0.113 | +4.94 / -4.04 | 7 |
| fair_fav | 18 | 66.7% | 64.2% | +3.58 | +0.199 | +3.65 / -6.69 | 2 |
| late_favorite | 8 | 62.5% | 85.4% | -18.51 | -2.313 | +1.30 / -8.33 | 2 |
| maker_fav | 9 | 55.6% | 86.1% | -27.50 | -3.056 | +1.16 / -8.32 | 2 |
| momentum | 9 | 44.4% | 61.6% | -15.84 | -1.760 | +3.65 / -6.09 | 2 |
| pct_scalp | 18 | 33.3% | n/a | -2.30 | -0.128 | +1.38 / -0.88 | 4 |
| scalp | 16 | 12.5% | n/a | -7.72 | -0.483 | +1.45 / -0.76 | 7 |
| ALL | 127 | 44.1% | n/a | -70.22 | -0.553 | +3.44 / -3.70 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
