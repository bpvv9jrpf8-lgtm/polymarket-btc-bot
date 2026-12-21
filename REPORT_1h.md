# BTC 1h paper trading report

Updated: 2026-12-21 00:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 100.0% | 57.3% | +12.65 | +4.217 | +4.22 / +0.00 | 0 |
| control_random | 301 | 53.2% | 51.9% | +27.34 | +0.091 | +3.27 / -3.52 | 5 |
| fair_03 | 328 | 45.1% | 45.7% | -34.21 | -0.104 | +4.72 / -4.07 | 14 |
| fair_10 | 284 | 40.8% | 44.6% | -119.02 | -0.419 | +4.30 / -3.68 | 12 |
| fair_fav | 307 | 62.9% | 63.3% | -25.86 | -0.084 | +3.45 / -6.07 | 8 |
| late_favorite | 154 | 87.0% | 86.1% | +11.01 | +0.071 | +1.34 / -8.43 | 2 |
| maker_fav | 215 | 83.7% | 85.1% | -29.90 | -0.139 | +1.47 / -8.40 | 3 |
| momentum | 209 | 56.5% | 61.4% | -113.96 | -0.545 | +3.75 / -6.11 | 6 |
| pct_scalp | 292 | 28.4% | n/a | -90.84 | -0.311 | +1.34 / -0.97 | 21 |
| scalp | 254 | 31.5% | n/a | -71.83 | -0.283 | +0.73 / -0.75 | 12 |
| ALL | 2347 | 51.8% | n/a | -434.62 | -0.185 | +2.84 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
