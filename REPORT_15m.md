# BTC 15m paper trading report

Updated: 2026-12-20 07:31 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 20 | 55.0% | 58.8% | -8.49 | -0.425 | +3.94 / -5.76 | 3 |
| control_random | 1111 | 48.6% | 49.3% | -120.32 | -0.108 | +3.36 / -3.38 | 12 |
| fade | 3 | 0.0% | 22.7% | -6.91 | -2.303 | +0.00 / -2.30 | 3 |
| fair_03 | 1225 | 50.2% | 49.3% | +60.36 | +0.049 | +4.19 / -4.12 | 12 |
| fair_10 | 1062 | 49.0% | 45.2% | +355.40 | +0.335 | +4.59 / -3.75 | 13 |
| fair_fav | 1120 | 67.9% | 65.1% | +271.51 | +0.242 | +3.27 / -6.18 | 4 |
| late_favorite | 490 | 85.7% | 87.0% | -73.80 | -0.151 | +1.26 / -8.61 | 3 |
| maker_fav | 570 | 79.8% | 86.4% | -372.40 | -0.653 | +1.34 / -8.56 | 3 |
| momentum | 662 | 66.0% | 62.4% | +210.31 | +0.318 | +3.67 / -6.20 | 4 |
| pct_scalp | 1031 | 38.5% | n/a | -200.93 | -0.195 | +1.54 / -1.28 | 11 |
| scalp | 453 | 41.5% | n/a | -109.88 | -0.243 | +0.97 / -1.11 | 15 |
| ALL | 7747 | 56.1% | n/a | +4.84 | +0.001 | +2.96 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
