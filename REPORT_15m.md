# BTC 15m paper trading report

Updated: 2026-12-04 18:31 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.5% | +7.20 | +3.602 | +3.60 / +0.00 | 0 |
| control_random | 91 | 56.0% | 51.4% | +39.50 | +0.434 | +3.06 / -2.91 | 4 |
| fair_03 | 107 | 50.5% | 48.1% | +20.31 | +0.190 | +4.28 / -3.98 | 6 |
| fair_10 | 93 | 49.5% | 44.8% | +39.54 | +0.425 | +4.52 / -3.58 | 10 |
| fair_fav | 92 | 66.3% | 65.7% | +1.34 | +0.015 | +3.13 / -6.12 | 3 |
| late_favorite | 45 | 86.7% | 88.0% | -6.78 | -0.151 | +1.15 / -8.61 | 1 |
| maker_fav | 44 | 79.5% | 86.1% | -28.80 | -0.655 | +1.37 / -8.52 | 1 |
| momentum | 58 | 65.5% | 60.9% | +24.17 | +0.417 | +3.92 / -6.23 | 2 |
| pct_scalp | 90 | 45.6% | n/a | -2.54 | -0.028 | +1.62 / -1.40 | 6 |
| scalp | 41 | 46.3% | n/a | -9.11 | -0.222 | +0.87 / -1.17 | 10 |
| ALL | 663 | 58.2% | n/a | +84.83 | +0.128 | +2.90 / -3.73 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
