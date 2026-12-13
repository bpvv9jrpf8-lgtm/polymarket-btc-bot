# BTC 1h paper trading report

Updated: 2026-12-13 12:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 177 | 50.8% | 53.3% | -50.48 | -0.285 | +3.17 / -3.86 | 5 |
| fair_03 | 192 | 46.4% | 46.6% | -12.55 | -0.065 | +4.69 / -4.17 | 14 |
| fair_10 | 169 | 38.5% | 46.3% | -139.16 | -0.823 | +4.24 / -3.99 | 12 |
| fair_fav | 183 | 63.9% | 63.3% | +3.31 | +0.018 | +3.51 / -6.16 | 8 |
| late_favorite | 97 | 86.6% | 86.1% | +2.91 | +0.030 | +1.34 / -8.45 | 2 |
| maker_fav | 125 | 80.8% | 85.0% | -52.40 | -0.419 | +1.48 / -8.42 | 3 |
| momentum | 124 | 54.8% | 61.1% | -84.16 | -0.679 | +3.81 / -6.12 | 6 |
| pct_scalp | 173 | 26.0% | n/a | -64.76 | -0.374 | +1.35 / -0.98 | 21 |
| scalp | 154 | 27.9% | n/a | -48.69 | -0.316 | +0.75 / -0.73 | 11 |
| ALL | 1395 | 50.4% | n/a | -442.21 | -0.317 | +2.85 / -3.54 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
