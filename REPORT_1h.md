# BTC 1h paper trading report

Updated: 2026-12-20 13:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 294 | 52.4% | 51.5% | +14.91 | +0.051 | +3.29 / -3.51 | 5 |
| fair_03 | 319 | 45.1% | 45.9% | -38.22 | -0.120 | +4.71 / -4.10 | 14 |
| fair_10 | 276 | 39.9% | 44.6% | -142.98 | -0.518 | +4.29 / -3.70 | 12 |
| fair_fav | 300 | 63.3% | 63.3% | -12.42 | -0.041 | +3.44 / -6.06 | 8 |
| late_favorite | 154 | 87.0% | 86.1% | +11.01 | +0.071 | +1.34 / -8.43 | 2 |
| maker_fav | 211 | 83.9% | 85.1% | -25.50 | -0.121 | +1.47 / -8.40 | 3 |
| momentum | 203 | 56.2% | 61.4% | -116.27 | -0.573 | +3.75 / -6.11 | 6 |
| pct_scalp | 285 | 28.4% | n/a | -88.86 | -0.312 | +1.35 / -0.97 | 21 |
| scalp | 248 | 31.9% | n/a | -68.95 | -0.278 | +0.73 / -0.75 | 12 |
| ALL | 2292 | 51.7% | n/a | -459.99 | -0.201 | +2.83 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
