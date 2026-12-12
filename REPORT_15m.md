# BTC 15m paper trading report

Updated: 2026-12-12 08:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 587 | 49.2% | 50.4% | -90.25 | -0.154 | +3.27 / -3.48 | 12 |
| fair_03 | 652 | 48.9% | 49.3% | -53.62 | -0.082 | +4.19 / -4.17 | 12 |
| fair_10 | 572 | 48.8% | 45.5% | +160.97 | +0.281 | +4.55 / -3.78 | 12 |
| fair_fav | 595 | 67.9% | 65.5% | +114.08 | +0.192 | +3.24 / -6.27 | 4 |
| late_favorite | 261 | 88.5% | 87.3% | +25.55 | +0.098 | +1.23 / -8.62 | 2 |
| maker_fav | 292 | 79.8% | 86.2% | -186.70 | -0.639 | +1.36 / -8.53 | 2 |
| momentum | 384 | 65.9% | 62.0% | +129.65 | +0.338 | +3.69 / -6.13 | 4 |
| pct_scalp | 549 | 39.3% | n/a | -101.72 | -0.185 | +1.59 / -1.34 | 11 |
| scalp | 246 | 38.2% | n/a | -86.30 | -0.351 | +0.93 / -1.14 | 15 |
| ALL | 4148 | 56.1% | n/a | -80.23 | -0.019 | +2.95 / -3.80 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
