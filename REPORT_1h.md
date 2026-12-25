# BTC 1h paper trading report

Updated: 2026-12-25 14:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 85.7% | 59.6% | +17.95 | +2.565 | +3.92 / -5.55 | 1 |
| control_random | 386 | 52.3% | 51.4% | +20.18 | +0.052 | +3.26 / -3.47 | 6 |
| fair_03 | 419 | 43.0% | 45.5% | -125.90 | -0.300 | +4.68 / -4.05 | 15 |
| fair_10 | 359 | 40.9% | 43.8% | -118.96 | -0.331 | +4.39 / -3.60 | 12 |
| fair_fav | 392 | 61.7% | 63.1% | -73.36 | -0.187 | +3.43 / -6.02 | 8 |
| late_favorite | 204 | 87.3% | 86.4% | +12.78 | +0.063 | +1.30 / -8.41 | 2 |
| maker_fav | 275 | 83.3% | 85.0% | -48.60 | -0.177 | +1.48 / -8.42 | 3 |
| momentum | 263 | 55.9% | 61.4% | -157.59 | -0.599 | +3.75 / -6.11 | 7 |
| pct_scalp | 371 | 29.9% | n/a | -101.67 | -0.274 | +1.36 / -0.97 | 21 |
| scalp | 327 | 32.4% | n/a | -88.36 | -0.270 | +0.72 / -0.74 | 12 |
| ALL | 3003 | 51.5% | n/a | -663.52 | -0.221 | +2.81 / -3.44 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
