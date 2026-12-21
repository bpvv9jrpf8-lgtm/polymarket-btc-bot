# BTC 1h paper trading report

Updated: 2026-12-21 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 314 | 53.5% | 52.2% | +28.92 | +0.092 | +3.27 / -3.57 | 5 |
| fair_03 | 343 | 45.2% | 45.7% | -34.63 | -0.101 | +4.74 / -4.09 | 14 |
| fair_10 | 296 | 40.9% | 44.8% | -129.36 | -0.437 | +4.32 / -3.73 | 12 |
| fair_fav | 321 | 62.3% | 63.1% | -41.14 | -0.128 | +3.46 / -6.06 | 8 |
| late_favorite | 161 | 87.6% | 86.1% | +19.35 | +0.120 | +1.33 / -8.43 | 2 |
| maker_fav | 224 | 83.5% | 85.1% | -35.30 | -0.158 | +1.47 / -8.39 | 3 |
| momentum | 219 | 55.3% | 61.4% | -145.15 | -0.663 | +3.75 / -6.11 | 7 |
| pct_scalp | 307 | 29.0% | n/a | -90.85 | -0.296 | +1.34 / -0.96 | 21 |
| scalp | 267 | 31.5% | n/a | -75.89 | -0.284 | +0.72 / -0.75 | 12 |
| ALL | 2456 | 51.7% | n/a | -487.83 | -0.199 | +2.84 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
