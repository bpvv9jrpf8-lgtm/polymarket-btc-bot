# BTC 1h paper trading report

Updated: 2026-12-19 08:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 271 | 51.7% | 51.4% | -2.90 | -0.011 | +3.32 / -3.58 | 5 |
| fair_03 | 296 | 45.9% | 46.2% | -22.23 | -0.075 | +4.74 / -4.16 | 14 |
| fair_10 | 258 | 40.3% | 44.4% | -117.27 | -0.455 | +4.35 / -3.70 | 12 |
| fair_fav | 278 | 62.6% | 62.9% | -22.00 | -0.079 | +3.50 / -6.08 | 8 |
| late_favorite | 142 | 87.3% | 86.0% | +14.90 | +0.105 | +1.35 / -8.44 | 2 |
| maker_fav | 194 | 83.5% | 85.0% | -29.10 | -0.150 | +1.48 / -8.40 | 3 |
| momentum | 191 | 56.0% | 61.3% | -109.70 | -0.574 | +3.75 / -6.08 | 6 |
| pct_scalp | 267 | 27.7% | n/a | -86.25 | -0.323 | +1.36 / -0.97 | 21 |
| scalp | 234 | 32.1% | n/a | -64.50 | -0.276 | +0.73 / -0.75 | 12 |
| ALL | 2133 | 51.5% | n/a | -431.74 | -0.202 | +2.86 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
