# BTC 15m paper trading report

Updated: 2026-12-05 17:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 66.7% | 61.3% | +1.45 | +0.484 | +3.60 / -5.75 | 1 |
| control_random | 170 | 54.1% | 50.0% | +64.00 | +0.376 | +3.15 / -2.90 | 5 |
| fair_03 | 194 | 47.4% | 46.2% | +14.82 | +0.076 | +4.41 / -3.83 | 11 |
| fair_10 | 167 | 45.5% | 42.0% | +52.43 | +0.314 | +4.72 / -3.37 | 12 |
| fair_fav | 165 | 66.7% | 65.7% | +8.29 | +0.050 | +3.14 / -6.13 | 4 |
| late_favorite | 67 | 86.6% | 87.6% | -8.69 | -0.130 | +1.19 / -8.63 | 1 |
| maker_fav | 76 | 81.6% | 86.7% | -39.00 | -0.513 | +1.31 / -8.58 | 1 |
| momentum | 106 | 64.2% | 61.0% | +28.39 | +0.268 | +3.81 / -6.07 | 3 |
| pct_scalp | 162 | 46.9% | n/a | +11.84 | +0.073 | +1.61 / -1.29 | 7 |
| scalp | 72 | 48.6% | n/a | -15.30 | -0.212 | +0.81 / -1.18 | 10 |
| ALL | 1182 | 56.8% | n/a | +118.24 | +0.100 | +2.93 / -3.62 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
