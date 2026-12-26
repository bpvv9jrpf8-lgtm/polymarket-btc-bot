# BTC 1h paper trading report

Updated: 2026-12-26 13:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 405 | 51.1% | 50.9% | -4.49 | -0.011 | +3.30 / -3.47 | 7 |
| fair_03 | 438 | 43.6% | 45.5% | -102.77 | -0.235 | +4.69 / -4.04 | 15 |
| fair_10 | 377 | 42.2% | 44.2% | -92.74 | -0.246 | +4.34 / -3.59 | 12 |
| fair_fav | 411 | 61.6% | 63.2% | -88.02 | -0.214 | +3.42 / -6.04 | 8 |
| late_favorite | 216 | 86.6% | 86.3% | +1.65 | +0.008 | +1.31 / -8.37 | 2 |
| maker_fav | 287 | 83.3% | 85.0% | -50.50 | -0.176 | +1.48 / -8.41 | 3 |
| momentum | 274 | 56.9% | 61.4% | -135.72 | -0.495 | +3.75 / -6.11 | 7 |
| pct_scalp | 389 | 30.1% | n/a | -105.37 | -0.271 | +1.35 / -0.97 | 21 |
| scalp | 343 | 32.7% | n/a | -90.26 | -0.263 | +0.72 / -0.74 | 12 |
| ALL | 3147 | 51.7% | n/a | -650.27 | -0.207 | +2.82 / -3.44 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
