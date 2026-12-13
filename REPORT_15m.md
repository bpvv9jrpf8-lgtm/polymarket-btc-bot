# BTC 15m paper trading report

Updated: 2026-12-13 12:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 664 | 48.8% | 49.6% | -77.74 | -0.117 | +3.31 / -3.39 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 737 | 49.8% | 49.5% | -8.00 | -0.011 | +4.17 / -4.15 | 12 |
| fair_10 | 647 | 49.3% | 45.8% | +199.91 | +0.309 | +4.50 / -3.77 | 12 |
| fair_fav | 672 | 68.5% | 65.3% | +181.95 | +0.271 | +3.26 / -6.22 | 4 |
| late_favorite | 291 | 89.0% | 87.3% | +43.85 | +0.151 | +1.24 / -8.64 | 2 |
| maker_fav | 331 | 81.6% | 86.3% | -155.70 | -0.470 | +1.35 / -8.53 | 2 |
| momentum | 414 | 66.9% | 62.2% | +175.23 | +0.423 | +3.67 / -6.14 | 4 |
| pct_scalp | 624 | 39.3% | n/a | -116.02 | -0.186 | +1.58 / -1.33 | 11 |
| scalp | 274 | 39.1% | n/a | -86.03 | -0.314 | +0.94 / -1.12 | 15 |
| ALL | 4665 | 56.5% | n/a | +163.23 | +0.035 | +2.94 / -3.74 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
