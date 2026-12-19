# BTC 1h paper trading report

Updated: 2026-12-19 20:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 280 | 52.1% | 51.2% | +14.87 | +0.053 | +3.39 / -3.58 | 5 |
| fair_03 | 305 | 45.9% | 46.4% | -29.27 | -0.096 | +4.73 / -4.19 | 14 |
| fair_10 | 267 | 39.7% | 44.7% | -143.94 | -0.539 | +4.33 / -3.74 | 12 |
| fair_fav | 287 | 62.0% | 62.8% | -34.84 | -0.121 | +3.51 / -6.05 | 8 |
| late_favorite | 147 | 86.4% | 86.0% | +2.46 | +0.017 | +1.35 / -8.43 | 2 |
| maker_fav | 202 | 83.2% | 85.0% | -37.20 | -0.184 | +1.48 / -8.40 | 3 |
| momentum | 196 | 55.6% | 61.3% | -120.34 | -0.614 | +3.75 / -6.09 | 6 |
| pct_scalp | 276 | 28.3% | n/a | -86.51 | -0.313 | +1.35 / -0.97 | 21 |
| scalp | 241 | 31.1% | n/a | -70.18 | -0.291 | +0.73 / -0.75 | 12 |
| ALL | 2203 | 51.2% | n/a | -497.66 | -0.226 | +2.87 / -3.48 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
