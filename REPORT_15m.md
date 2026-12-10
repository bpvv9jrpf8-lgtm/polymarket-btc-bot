# BTC 15m paper trading report

Updated: 2026-12-10 16:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 71.4% | 61.0% | +6.96 | +0.994 | +3.81 / -6.05 | 1 |
| control_random | 469 | 50.7% | 51.3% | -40.73 | -0.087 | +3.25 / -3.52 | 12 |
| fair_03 | 523 | 49.5% | 48.6% | +24.70 | +0.047 | +4.29 / -4.12 | 11 |
| fair_10 | 458 | 46.7% | 44.4% | +85.85 | +0.187 | +4.62 / -3.70 | 12 |
| fair_fav | 470 | 66.6% | 65.4% | +34.35 | +0.073 | +3.25 / -6.25 | 4 |
| late_favorite | 201 | 88.6% | 87.1% | +24.56 | +0.122 | +1.24 / -8.56 | 2 |
| maker_fav | 226 | 77.9% | 86.2% | -187.50 | -0.830 | +1.36 / -8.53 | 2 |
| momentum | 316 | 63.6% | 62.0% | +34.33 | +0.109 | +3.68 / -6.13 | 4 |
| pct_scalp | 440 | 40.2% | n/a | -76.30 | -0.173 | +1.59 / -1.36 | 11 |
| scalp | 197 | 37.1% | n/a | -70.77 | -0.359 | +0.91 / -1.11 | 15 |
| ALL | 3307 | 55.5% | n/a | -164.56 | -0.050 | +2.97 / -3.82 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
