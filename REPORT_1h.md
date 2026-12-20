# BTC 1h paper trading report

Updated: 2026-12-20 19:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 100.0% | 57.3% | +12.65 | +4.217 | +4.22 / +0.00 | 0 |
| control_random | 297 | 52.5% | 51.6% | +16.47 | +0.055 | +3.29 / -3.52 | 5 |
| fair_03 | 324 | 45.4% | 45.8% | -28.53 | -0.088 | +4.71 / -4.07 | 14 |
| fair_10 | 280 | 40.7% | 44.8% | -126.37 | -0.451 | +4.28 / -3.70 | 12 |
| fair_fav | 304 | 63.5% | 63.3% | -7.21 | -0.024 | +3.45 / -6.06 | 8 |
| late_favorite | 154 | 87.0% | 86.1% | +11.01 | +0.071 | +1.34 / -8.43 | 2 |
| maker_fav | 213 | 83.6% | 85.1% | -32.20 | -0.151 | +1.47 / -8.40 | 3 |
| momentum | 206 | 56.8% | 61.4% | -105.61 | -0.513 | +3.74 / -6.11 | 6 |
| pct_scalp | 289 | 28.7% | n/a | -88.14 | -0.305 | +1.34 / -0.97 | 21 |
| scalp | 252 | 31.3% | n/a | -71.53 | -0.284 | +0.73 / -0.75 | 12 |
| ALL | 2322 | 51.9% | n/a | -419.46 | -0.181 | +2.84 / -3.43 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
