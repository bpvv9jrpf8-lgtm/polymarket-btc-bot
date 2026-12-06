# BTC 1h paper trading report

Updated: 2026-12-06 15:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 55 | 49.1% | 55.0% | -34.57 | -0.629 | +3.33 / -4.44 | 4 |
| fair_03 | 60 | 43.3% | 41.6% | +7.39 | +0.123 | +5.25 / -3.80 | 5 |
| fair_10 | 54 | 37.0% | 44.8% | -44.14 | -0.817 | +4.11 / -3.71 | 7 |
| fair_fav | 57 | 68.4% | 62.3% | +32.24 | +0.566 | +3.72 / -6.26 | 3 |
| late_favorite | 29 | 82.8% | 86.1% | -10.51 | -0.362 | +1.33 / -8.47 | 2 |
| maker_fav | 36 | 77.8% | 85.3% | -27.20 | -0.756 | +1.45 / -8.46 | 2 |
| momentum | 36 | 61.1% | 61.5% | -3.15 | -0.088 | +3.72 / -6.08 | 2 |
| pct_scalp | 57 | 26.3% | n/a | -19.23 | -0.337 | +1.44 / -0.97 | 9 |
| scalp | 50 | 26.0% | n/a | -21.12 | -0.422 | +0.82 / -0.86 | 7 |
| ALL | 434 | 49.3% | n/a | -120.28 | -0.277 | +2.99 / -3.46 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
