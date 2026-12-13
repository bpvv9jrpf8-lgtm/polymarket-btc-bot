# BTC 15m paper trading report

Updated: 2026-12-13 18:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 683 | 48.8% | 49.6% | -84.05 | -0.123 | +3.31 / -3.39 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 759 | 49.9% | 49.6% | -7.03 | -0.009 | +4.18 / -4.19 | 12 |
| fair_10 | 668 | 49.0% | 45.8% | +181.51 | +0.272 | +4.51 / -3.79 | 12 |
| fair_fav | 693 | 68.1% | 65.2% | +169.44 | +0.245 | +3.27 / -6.22 | 4 |
| late_favorite | 300 | 89.0% | 87.3% | +43.87 | +0.146 | +1.23 / -8.63 | 2 |
| maker_fav | 343 | 81.9% | 86.3% | -148.40 | -0.433 | +1.36 / -8.54 | 2 |
| momentum | 427 | 66.7% | 62.3% | +170.22 | +0.399 | +3.67 / -6.16 | 4 |
| pct_scalp | 644 | 39.1% | n/a | -124.01 | -0.193 | +1.58 / -1.33 | 11 |
| scalp | 284 | 39.4% | n/a | -85.96 | -0.303 | +0.95 / -1.12 | 15 |
| ALL | 4812 | 56.4% | n/a | +121.36 | +0.025 | +2.94 / -3.75 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
