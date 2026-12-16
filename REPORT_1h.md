# BTC 1h paper trading report

Updated: 2026-12-16 05:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 215 | 49.8% | 51.6% | -48.40 | -0.225 | +3.27 / -3.69 | 5 |
| fair_03 | 235 | 44.7% | 46.6% | -55.44 | -0.236 | +4.62 / -4.16 | 14 |
| fair_10 | 206 | 37.9% | 44.7% | -149.33 | -0.725 | +4.25 / -3.76 | 12 |
| fair_fav | 222 | 65.3% | 63.3% | +35.02 | +0.158 | +3.49 / -6.12 | 8 |
| late_favorite | 116 | 87.9% | 86.1% | +17.86 | +0.154 | +1.33 / -8.43 | 2 |
| maker_fav | 151 | 83.4% | 85.0% | -23.50 | -0.156 | +1.48 / -8.41 | 3 |
| momentum | 154 | 57.1% | 61.3% | -71.09 | -0.462 | +3.74 / -6.07 | 6 |
| pct_scalp | 211 | 24.2% | n/a | -84.98 | -0.403 | +1.35 / -0.96 | 21 |
| scalp | 188 | 31.4% | n/a | -51.81 | -0.276 | +0.73 / -0.73 | 12 |
| ALL | 1699 | 50.7% | n/a | -427.92 | -0.252 | +2.83 / -3.43 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
