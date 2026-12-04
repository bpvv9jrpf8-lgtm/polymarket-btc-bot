# BTC 15m paper trading report

Updated: 2026-12-04 07:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 63.0% | +3.65 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 51 | 52.9% | 50.6% | +9.99 | +0.196 | +3.06 / -3.02 | 4 |
| fair_03 | 65 | 49.2% | 47.2% | +10.31 | +0.159 | +4.25 / -3.81 | 6 |
| fair_10 | 55 | 52.7% | 44.5% | +43.11 | +0.784 | +4.44 / -3.30 | 3 |
| fair_fav | 54 | 74.1% | 66.1% | +40.61 | +0.752 | +3.17 / -6.16 | 3 |
| late_favorite | 23 | 87.0% | 86.9% | -0.34 | -0.015 | +1.30 / -8.79 | 1 |
| maker_fav | 26 | 88.5% | 85.8% | +6.90 | +0.265 | +1.38 / -8.30 | 1 |
| momentum | 32 | 65.6% | 61.2% | +12.75 | +0.398 | +3.93 / -6.34 | 2 |
| pct_scalp | 52 | 48.1% | n/a | +2.83 | +0.054 | +1.67 / -1.44 | 5 |
| scalp | 20 | 45.0% | n/a | -6.10 | -0.305 | +0.95 / -1.33 | 5 |
| ALL | 379 | 59.9% | n/a | +123.72 | +0.326 | +2.94 / -3.58 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
