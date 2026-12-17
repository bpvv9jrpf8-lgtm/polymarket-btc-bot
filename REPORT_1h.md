# BTC 1h paper trading report

Updated: 2026-12-17 10:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 238 | 50.8% | 51.8% | -31.66 | -0.133 | +3.21 / -3.59 | 5 |
| fair_03 | 259 | 46.3% | 46.3% | -11.32 | -0.044 | +4.68 / -4.12 | 14 |
| fair_10 | 226 | 38.9% | 44.1% | -125.75 | -0.556 | +4.33 / -3.67 | 12 |
| fair_fav | 245 | 65.3% | 63.2% | +39.87 | +0.163 | +3.49 / -6.11 | 8 |
| late_favorite | 123 | 87.8% | 86.1% | +17.98 | +0.146 | +1.34 / -8.42 | 2 |
| maker_fav | 170 | 83.5% | 85.0% | -24.70 | -0.145 | +1.48 / -8.41 | 3 |
| momentum | 168 | 56.5% | 61.2% | -86.38 | -0.514 | +3.75 / -6.06 | 6 |
| pct_scalp | 234 | 25.6% | n/a | -85.04 | -0.363 | +1.36 / -0.96 | 21 |
| scalp | 206 | 32.0% | n/a | -55.05 | -0.267 | +0.72 / -0.73 | 12 |
| ALL | 1870 | 51.4% | n/a | -358.30 | -0.192 | +2.84 / -3.40 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
