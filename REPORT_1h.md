# BTC 1h paper trading report

Updated: 2026-12-23 10:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 345 | 52.8% | 51.5% | +29.28 | +0.085 | +3.29 / -3.50 | 6 |
| fair_03 | 376 | 44.4% | 45.6% | -60.58 | -0.161 | +4.74 / -4.08 | 14 |
| fair_10 | 322 | 41.3% | 44.4% | -113.90 | -0.354 | +4.38 / -3.69 | 12 |
| fair_fav | 352 | 61.4% | 63.1% | -78.43 | -0.223 | +3.45 / -6.06 | 8 |
| late_favorite | 177 | 87.6% | 86.3% | +18.70 | +0.106 | +1.31 / -8.40 | 2 |
| maker_fav | 247 | 84.2% | 85.1% | -22.10 | -0.089 | +1.47 / -8.43 | 3 |
| momentum | 236 | 55.5% | 61.4% | -151.67 | -0.643 | +3.74 / -6.11 | 7 |
| pct_scalp | 335 | 30.1% | n/a | -88.74 | -0.265 | +1.36 / -0.96 | 21 |
| scalp | 292 | 32.2% | n/a | -79.45 | -0.272 | +0.73 / -0.75 | 12 |
| ALL | 2686 | 51.8% | n/a | -530.69 | -0.198 | +2.83 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
