# BTC 1h paper trading report

Updated: 2026-12-11 09:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 139 | 48.9% | 52.1% | -49.43 | -0.356 | +3.44 / -4.00 | 5 |
| fair_03 | 151 | 47.7% | 46.4% | +12.37 | +0.082 | +4.81 / -4.22 | 14 |
| fair_10 | 132 | 37.1% | 46.5% | -129.85 | -0.984 | +4.39 / -4.15 | 12 |
| fair_fav | 145 | 62.8% | 63.0% | -9.47 | -0.065 | +3.54 / -6.14 | 8 |
| late_favorite | 75 | 84.0% | 85.8% | -15.08 | -0.201 | +1.37 / -8.47 | 2 |
| maker_fav | 98 | 77.6% | 84.9% | -71.60 | -0.731 | +1.50 / -8.42 | 3 |
| momentum | 98 | 51.0% | 60.8% | -100.30 | -1.023 | +3.86 / -6.11 | 6 |
| pct_scalp | 138 | 23.2% | n/a | -58.59 | -0.425 | +1.41 / -0.98 | 21 |
| scalp | 127 | 27.6% | n/a | -40.92 | -0.322 | +0.78 / -0.74 | 10 |
| ALL | 1103 | 48.6% | n/a | -462.87 | -0.420 | +2.95 / -3.61 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
