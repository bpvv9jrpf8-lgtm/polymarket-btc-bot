# BTC 1h paper trading report

Updated: 2026-12-22 17:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 333 | 53.5% | 51.8% | +43.54 | +0.131 | +3.30 / -3.50 | 5 |
| fair_03 | 362 | 45.0% | 45.7% | -42.47 | -0.117 | +4.73 / -4.09 | 14 |
| fair_10 | 312 | 41.7% | 44.4% | -98.38 | -0.315 | +4.37 / -3.66 | 12 |
| fair_fav | 340 | 61.8% | 63.1% | -60.40 | -0.178 | +3.46 / -6.05 | 8 |
| late_favorite | 171 | 87.7% | 86.2% | +21.33 | +0.125 | +1.32 / -8.42 | 2 |
| maker_fav | 238 | 84.0% | 85.0% | -23.90 | -0.100 | +1.48 / -8.41 | 3 |
| momentum | 230 | 55.7% | 61.5% | -144.58 | -0.629 | +3.75 / -6.13 | 7 |
| pct_scalp | 323 | 29.1% | n/a | -92.96 | -0.288 | +1.35 / -0.96 | 21 |
| scalp | 282 | 31.2% | n/a | -81.34 | -0.288 | +0.73 / -0.75 | 12 |
| ALL | 2595 | 51.8% | n/a | -462.96 | -0.178 | +2.85 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
