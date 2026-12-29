# BTC 15m paper trading report

Updated: 2026-12-29 04:31 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 31 | 54.8% | 58.1% | -11.74 | -0.379 | +4.00 / -5.70 | 3 |
| control_random | 1692 | 49.4% | 49.4% | -54.17 | -0.032 | +3.36 / -3.35 | 12 |
| fade | 9 | 22.2% | 22.7% | -0.73 | -0.081 | +7.51 / -2.25 | 5 |
| fair_03 | 1857 | 50.5% | 49.3% | +141.82 | +0.076 | +4.20 / -4.13 | 12 |
| fair_10 | 1617 | 49.9% | 45.1% | +702.79 | +0.435 | +4.61 / -3.72 | 13 |
| fair_fav | 1698 | 68.1% | 64.9% | +457.20 | +0.269 | +3.28 / -6.15 | 5 |
| late_favorite | 775 | 85.9% | 86.9% | -96.37 | -0.124 | +1.27 / -8.62 | 3 |
| maker_fav | 875 | 80.8% | 86.3% | -480.00 | -0.549 | +1.36 / -8.57 | 3 |
| momentum | 965 | 66.6% | 62.4% | +366.38 | +0.380 | +3.68 / -6.20 | 4 |
| pct_scalp | 1553 | 37.5% | n/a | -353.72 | -0.228 | +1.55 / -1.29 | 12 |
| scalp | 647 | 45.1% | n/a | -73.13 | -0.113 | +1.06 / -1.08 | 15 |
| ALL | 11719 | 56.7% | n/a | +598.33 | +0.051 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
