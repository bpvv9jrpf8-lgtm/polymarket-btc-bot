# BTC 1h paper trading report

Updated: 2026-12-11 15:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 144 | 48.6% | 51.5% | -47.84 | -0.332 | +3.49 / -3.95 | 5 |
| fair_03 | 156 | 48.7% | 46.5% | +27.22 | +0.175 | +4.79 / -4.21 | 14 |
| fair_10 | 137 | 38.7% | 46.9% | -117.90 | -0.861 | +4.40 / -4.18 | 12 |
| fair_fav | 150 | 63.3% | 62.8% | +0.39 | +0.003 | +3.56 / -6.15 | 8 |
| late_favorite | 77 | 83.1% | 85.8% | -22.23 | -0.289 | +1.37 / -8.45 | 2 |
| maker_fav | 101 | 78.2% | 84.9% | -67.10 | -0.664 | +1.50 / -8.42 | 3 |
| momentum | 102 | 51.0% | 60.7% | -104.20 | -1.022 | +3.87 / -6.11 | 6 |
| pct_scalp | 143 | 22.4% | n/a | -63.39 | -0.443 | +1.41 / -0.98 | 21 |
| scalp | 131 | 29.0% | n/a | -39.62 | -0.302 | +0.76 / -0.74 | 10 |
| ALL | 1141 | 49.0% | n/a | -434.67 | -0.381 | +2.97 / -3.60 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
