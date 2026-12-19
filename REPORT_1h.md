# BTC 1h paper trading report

Updated: 2026-12-19 14:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 276 | 51.8% | 51.5% | -2.20 | -0.008 | +3.34 / -3.61 | 5 |
| fair_03 | 301 | 45.5% | 46.4% | -39.37 | -0.131 | +4.72 / -4.18 | 14 |
| fair_10 | 263 | 39.9% | 44.5% | -131.88 | -0.501 | +4.33 / -3.71 | 12 |
| fair_fav | 283 | 62.2% | 62.8% | -31.64 | -0.112 | +3.50 / -6.06 | 8 |
| late_favorite | 145 | 86.9% | 86.0% | +9.22 | +0.064 | +1.34 / -8.42 | 2 |
| maker_fav | 198 | 83.3% | 85.0% | -32.70 | -0.165 | +1.48 / -8.40 | 3 |
| momentum | 193 | 56.0% | 61.3% | -112.00 | -0.580 | +3.75 / -6.08 | 6 |
| pct_scalp | 272 | 27.9% | n/a | -86.92 | -0.320 | +1.36 / -0.97 | 21 |
| scalp | 239 | 31.4% | n/a | -68.59 | -0.287 | +0.73 / -0.75 | 12 |
| ALL | 2172 | 51.2% | n/a | -488.78 | -0.225 | +2.86 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
