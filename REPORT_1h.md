# BTC 1h paper trading report

Updated: 2026-12-12 19:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 166 | 50.0% | 52.7% | -51.48 | -0.310 | +3.29 / -3.91 | 5 |
| fair_03 | 179 | 46.4% | 46.9% | -18.60 | -0.104 | +4.70 / -4.25 | 14 |
| fair_10 | 157 | 39.5% | 46.8% | -122.22 | -0.778 | +4.28 / -4.08 | 12 |
| fair_fav | 172 | 64.0% | 63.2% | +5.39 | +0.031 | +3.53 / -6.18 | 8 |
| late_favorite | 92 | 85.9% | 86.0% | -3.87 | -0.042 | +1.34 / -8.45 | 2 |
| maker_fav | 119 | 80.7% | 85.1% | -52.70 | -0.443 | +1.47 / -8.43 | 3 |
| momentum | 117 | 53.8% | 61.0% | -89.32 | -0.763 | +3.84 / -6.13 | 6 |
| pct_scalp | 164 | 24.4% | n/a | -64.77 | -0.395 | +1.38 / -0.97 | 21 |
| scalp | 147 | 29.3% | n/a | -44.07 | -0.300 | +0.75 / -0.73 | 10 |
| ALL | 1314 | 50.2% | n/a | -437.90 | -0.333 | +2.87 / -3.57 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
