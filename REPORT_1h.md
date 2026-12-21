# BTC 1h paper trading report

Updated: 2026-12-21 06:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 100.0% | 57.3% | +12.65 | +4.217 | +4.22 / +0.00 | 0 |
| control_random | 306 | 53.3% | 52.1% | +25.51 | +0.083 | +3.29 / -3.57 | 5 |
| fair_03 | 333 | 45.3% | 45.7% | -27.96 | -0.084 | +4.74 / -4.09 | 14 |
| fair_10 | 288 | 40.6% | 44.8% | -131.31 | -0.456 | +4.32 / -3.72 | 12 |
| fair_fav | 312 | 62.2% | 63.2% | -44.61 | -0.143 | +3.45 / -6.06 | 8 |
| late_favorite | 158 | 87.3% | 86.1% | +16.21 | +0.103 | +1.34 / -8.43 | 2 |
| maker_fav | 218 | 83.5% | 85.1% | -34.70 | -0.159 | +1.47 / -8.39 | 3 |
| momentum | 213 | 55.4% | 61.5% | -140.15 | -0.658 | +3.75 / -6.13 | 6 |
| pct_scalp | 297 | 29.0% | n/a | -89.02 | -0.300 | +1.34 / -0.97 | 21 |
| scalp | 259 | 31.7% | n/a | -72.50 | -0.280 | +0.73 / -0.75 | 12 |
| ALL | 2387 | 51.7% | n/a | -485.88 | -0.204 | +2.84 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
