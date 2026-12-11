# BTC 15m paper trading report

Updated: 2026-12-11 03:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 62.5% | 60.9% | +0.91 | +0.113 | +3.81 / -6.05 | 1 |
| control_random | 507 | 50.3% | 50.9% | -46.32 | -0.091 | +3.27 / -3.49 | 12 |
| fair_03 | 566 | 49.5% | 48.9% | +7.75 | +0.014 | +4.25 / -4.13 | 11 |
| fair_10 | 497 | 48.3% | 45.0% | +144.46 | +0.291 | +4.61 / -3.74 | 12 |
| fair_fav | 512 | 67.4% | 65.6% | +70.61 | +0.138 | +3.24 / -6.28 | 4 |
| late_favorite | 217 | 88.5% | 87.2% | +22.33 | +0.103 | +1.24 / -8.60 | 2 |
| maker_fav | 248 | 78.2% | 86.2% | -198.50 | -0.800 | +1.35 / -8.52 | 2 |
| momentum | 342 | 64.0% | 62.0% | +52.98 | +0.155 | +3.67 / -6.11 | 4 |
| pct_scalp | 477 | 40.0% | n/a | -84.37 | -0.177 | +1.58 / -1.35 | 11 |
| scalp | 215 | 38.1% | n/a | -75.28 | -0.350 | +0.95 / -1.15 | 15 |
| ALL | 3589 | 55.8% | n/a | -105.43 | -0.029 | +2.97 / -3.82 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
