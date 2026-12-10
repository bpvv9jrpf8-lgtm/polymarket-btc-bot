# BTC 15m paper trading report

Updated: 2026-12-10 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 62.5% | 60.9% | +0.91 | +0.113 | +3.81 / -6.05 | 1 |
| control_random | 491 | 50.5% | 51.0% | -42.66 | -0.087 | +3.26 / -3.50 | 12 |
| fair_03 | 545 | 49.5% | 48.9% | +10.95 | +0.020 | +4.26 / -4.14 | 11 |
| fair_10 | 479 | 47.2% | 44.7% | +96.29 | +0.201 | +4.60 / -3.73 | 12 |
| fair_fav | 492 | 67.1% | 65.5% | +54.90 | +0.112 | +3.24 / -6.27 | 4 |
| late_favorite | 214 | 88.8% | 87.2% | +29.38 | +0.137 | +1.24 / -8.58 | 2 |
| maker_fav | 240 | 78.3% | 86.2% | -190.00 | -0.792 | +1.35 / -8.52 | 2 |
| momentum | 331 | 64.0% | 62.0% | +50.61 | +0.153 | +3.67 / -6.11 | 4 |
| pct_scalp | 460 | 40.0% | n/a | -83.01 | -0.180 | +1.59 / -1.36 | 11 |
| scalp | 206 | 36.4% | n/a | -82.41 | -0.400 | +0.91 / -1.15 | 15 |
| ALL | 3466 | 55.6% | n/a | -155.05 | -0.045 | +2.96 / -3.82 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
