# BTC 1h paper trading report

Updated: 2026-12-10 10:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 122 | 51.6% | 52.7% | -17.52 | -0.144 | +3.44 / -3.97 | 5 |
| fair_03 | 133 | 48.1% | 45.2% | +33.31 | +0.250 | +4.89 / -4.05 | 14 |
| fair_10 | 119 | 37.8% | 46.3% | -106.25 | -0.893 | +4.27 / -4.04 | 12 |
| fair_fav | 127 | 65.4% | 62.9% | +25.86 | +0.204 | +3.56 / -6.13 | 8 |
| late_favorite | 67 | 82.1% | 85.9% | -27.26 | -0.407 | +1.35 / -8.47 | 2 |
| maker_fav | 88 | 77.3% | 84.9% | -66.70 | -0.758 | +1.50 / -8.43 | 3 |
| momentum | 84 | 52.4% | 60.6% | -73.22 | -0.872 | +3.84 / -6.06 | 6 |
| pct_scalp | 122 | 23.8% | n/a | -49.24 | -0.404 | +1.40 / -0.97 | 21 |
| scalp | 113 | 27.4% | n/a | -36.63 | -0.324 | +0.81 / -0.75 | 10 |
| ALL | 975 | 49.4% | n/a | -317.65 | -0.326 | +2.96 / -3.54 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
