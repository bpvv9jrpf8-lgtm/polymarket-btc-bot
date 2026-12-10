# BTC 1h paper trading report

Updated: 2026-12-10 05:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 119 | 51.3% | 52.7% | -21.16 | -0.178 | +3.49 / -4.03 | 5 |
| fair_03 | 129 | 47.3% | 44.7% | +27.20 | +0.211 | +4.95 / -4.04 | 14 |
| fair_10 | 115 | 35.7% | 45.5% | -118.48 | -1.030 | +4.39 / -4.04 | 12 |
| fair_fav | 123 | 64.2% | 62.9% | +10.85 | +0.088 | +3.55 / -6.13 | 8 |
| late_favorite | 65 | 81.5% | 85.8% | -29.42 | -0.453 | +1.36 / -8.47 | 2 |
| maker_fav | 86 | 76.7% | 84.8% | -69.70 | -0.810 | +1.50 / -8.43 | 3 |
| momentum | 82 | 51.2% | 60.4% | -79.33 | -0.967 | +3.88 / -6.06 | 6 |
| pct_scalp | 119 | 23.5% | n/a | -48.75 | -0.410 | +1.41 / -0.97 | 21 |
| scalp | 110 | 27.3% | n/a | -36.34 | -0.330 | +0.81 / -0.76 | 10 |
| ALL | 948 | 48.6% | n/a | -365.11 | -0.385 | +2.98 / -3.57 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
