# BTC 1h paper trading report

Updated: 2026-12-14 11:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 192 | 49.5% | 52.1% | -57.27 | -0.298 | +3.22 / -3.75 | 5 |
| fair_03 | 211 | 46.0% | 46.8% | -27.64 | -0.131 | +4.64 / -4.19 | 14 |
| fair_10 | 185 | 38.4% | 45.7% | -142.58 | -0.771 | +4.22 / -3.88 | 12 |
| fair_fav | 201 | 64.7% | 63.4% | +17.39 | +0.087 | +3.49 / -6.15 | 8 |
| late_favorite | 106 | 87.7% | 86.1% | +14.99 | +0.141 | +1.34 / -8.45 | 2 |
| maker_fav | 132 | 81.8% | 85.0% | -41.80 | -0.317 | +1.48 / -8.42 | 3 |
| momentum | 137 | 56.9% | 61.2% | -65.37 | -0.477 | +3.77 / -6.09 | 6 |
| pct_scalp | 192 | 25.0% | n/a | -75.13 | -0.391 | +1.35 / -0.97 | 21 |
| scalp | 170 | 30.0% | n/a | -50.47 | -0.297 | +0.74 / -0.74 | 12 |
| ALL | 1527 | 50.6% | n/a | -424.13 | -0.278 | +2.84 / -3.47 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
