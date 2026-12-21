# BTC 15m paper trading report

Updated: 2026-12-21 12:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 22 | 59.1% | 59.0% | -0.99 | -0.045 | +3.91 / -5.76 | 3 |
| control_random | 1192 | 49.2% | 49.6% | -81.69 | -0.069 | +3.36 / -3.39 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1313 | 50.0% | 49.3% | +32.72 | +0.025 | +4.18 / -4.14 | 12 |
| fair_10 | 1138 | 48.9% | 45.2% | +365.44 | +0.321 | +4.59 / -3.76 | 13 |
| fair_fav | 1201 | 67.9% | 65.0% | +283.44 | +0.236 | +3.27 / -6.17 | 4 |
| late_favorite | 538 | 85.5% | 87.0% | -94.87 | -0.176 | +1.26 / -8.64 | 3 |
| maker_fav | 613 | 79.9% | 86.4% | -394.20 | -0.643 | +1.35 / -8.56 | 3 |
| momentum | 708 | 66.1% | 62.4% | +230.01 | +0.325 | +3.67 / -6.20 | 4 |
| pct_scalp | 1105 | 38.3% | n/a | -216.48 | -0.196 | +1.55 / -1.28 | 11 |
| scalp | 479 | 41.3% | n/a | -115.61 | -0.241 | +0.97 / -1.10 | 15 |
| ALL | 8313 | 56.1% | n/a | -1.26 | -0.000 | +2.95 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
