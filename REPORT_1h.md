# BTC 1h paper trading report

Updated: 2026-12-15 18:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 207 | 50.2% | 51.6% | -36.88 | -0.178 | +3.29 / -3.68 | 5 |
| fair_03 | 226 | 45.1% | 46.8% | -49.12 | -0.217 | +4.62 / -4.20 | 14 |
| fair_10 | 198 | 38.9% | 45.2% | -132.90 | -0.671 | +4.25 / -3.81 | 12 |
| fair_fav | 215 | 64.7% | 63.4% | +16.46 | +0.077 | +3.47 / -6.13 | 8 |
| late_favorite | 112 | 87.5% | 86.1% | +12.95 | +0.116 | +1.34 / -8.43 | 2 |
| maker_fav | 144 | 82.6% | 85.0% | -33.60 | -0.233 | +1.48 / -8.41 | 3 |
| momentum | 148 | 56.8% | 61.1% | -71.21 | -0.481 | +3.77 / -6.06 | 6 |
| pct_scalp | 205 | 24.4% | n/a | -81.97 | -0.400 | +1.36 / -0.97 | 21 |
| scalp | 182 | 31.3% | n/a | -50.41 | -0.277 | +0.73 / -0.73 | 12 |
| ALL | 1638 | 50.7% | n/a | -422.93 | -0.258 | +2.84 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
