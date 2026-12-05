# BTC 15m paper trading report

Updated: 2026-12-05 00:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.5% | +7.20 | +3.602 | +3.60 / +0.00 | 0 |
| control_random | 109 | 55.0% | 51.6% | +34.19 | +0.314 | +2.86 / -2.81 | 4 |
| fair_03 | 129 | 47.3% | 47.6% | -9.57 | -0.074 | +4.24 / -3.94 | 10 |
| fair_10 | 111 | 44.1% | 42.8% | +10.35 | +0.093 | +4.52 / -3.41 | 11 |
| fair_fav | 109 | 67.0% | 65.6% | +9.67 | +0.089 | +3.14 / -6.10 | 3 |
| late_favorite | 46 | 87.0% | 88.0% | -5.90 | -0.128 | +1.14 / -8.61 | 1 |
| maker_fav | 49 | 81.6% | 86.2% | -22.30 | -0.455 | +1.36 / -8.52 | 1 |
| momentum | 69 | 66.7% | 61.2% | +34.24 | +0.496 | +3.82 / -6.16 | 2 |
| pct_scalp | 110 | 47.3% | n/a | +7.22 | +0.066 | +1.64 / -1.34 | 6 |
| scalp | 48 | 47.9% | n/a | -8.44 | -0.176 | +0.84 / -1.11 | 10 |
| ALL | 782 | 57.0% | n/a | +56.67 | +0.072 | +2.84 / -3.61 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
