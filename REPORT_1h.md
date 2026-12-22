# BTC 1h paper trading report

Updated: 2026-12-22 05:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 323 | 53.3% | 52.0% | +29.58 | +0.092 | +3.28 / -3.55 | 5 |
| fair_03 | 352 | 44.9% | 45.8% | -47.42 | -0.135 | +4.72 / -4.08 | 14 |
| fair_10 | 304 | 40.8% | 44.6% | -127.66 | -0.420 | +4.32 / -3.69 | 12 |
| fair_fav | 330 | 62.1% | 63.1% | -47.43 | -0.144 | +3.45 / -6.04 | 8 |
| late_favorite | 165 | 87.9% | 86.2% | +23.48 | +0.142 | +1.32 / -8.43 | 2 |
| maker_fav | 230 | 83.9% | 85.1% | -26.20 | -0.114 | +1.47 / -8.39 | 3 |
| momentum | 224 | 55.8% | 61.4% | -137.09 | -0.612 | +3.75 / -6.11 | 7 |
| pct_scalp | 314 | 29.3% | n/a | -89.10 | -0.284 | +1.35 / -0.96 | 21 |
| scalp | 274 | 30.7% | n/a | -80.66 | -0.294 | +0.72 / -0.74 | 12 |
| ALL | 2520 | 51.7% | n/a | -486.30 | -0.193 | +2.84 / -3.44 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
