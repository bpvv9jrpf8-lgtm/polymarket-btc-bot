# BTC 15m paper trading report

Updated: 2026-12-24 09:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 61.5% | 58.8% | +5.91 | +0.227 | +4.01 / -5.82 | 3 |
| control_random | 1390 | 49.2% | 49.0% | -25.02 | -0.018 | +3.40 / -3.33 | 12 |
| fade | 5 | 0.0% | 22.6% | -11.48 | -2.296 | +0.00 / -2.30 | 5 |
| fair_03 | 1531 | 50.0% | 49.4% | +19.88 | +0.013 | +4.19 / -4.16 | 12 |
| fair_10 | 1327 | 48.6% | 45.0% | +423.20 | +0.319 | +4.62 / -3.75 | 13 |
| fair_fav | 1402 | 68.2% | 65.0% | +389.56 | +0.278 | +3.28 / -6.16 | 4 |
| late_favorite | 633 | 85.9% | 87.0% | -80.33 | -0.127 | +1.27 / -8.64 | 3 |
| maker_fav | 724 | 80.4% | 86.4% | -432.70 | -0.598 | +1.35 / -8.57 | 3 |
| momentum | 824 | 66.3% | 62.3% | +283.43 | +0.344 | +3.67 / -6.18 | 4 |
| pct_scalp | 1293 | 38.6% | n/a | -243.76 | -0.189 | +1.55 / -1.28 | 11 |
| scalp | 553 | 42.3% | n/a | -108.99 | -0.197 | +1.01 / -1.08 | 15 |
| ALL | 9708 | 56.4% | n/a | +219.71 | +0.023 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
