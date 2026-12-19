# BTC 15m paper trading report

Updated: 2026-12-19 20:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 19 | 52.6% | 58.7% | -12.44 | -0.655 | +3.94 / -5.76 | 3 |
| control_random | 1070 | 48.1% | 49.0% | -134.55 | -0.126 | +3.38 / -3.38 | 12 |
| fade | 3 | 0.0% | 22.7% | -6.91 | -2.303 | +0.00 / -2.30 | 3 |
| fair_03 | 1181 | 50.0% | 49.2% | +46.04 | +0.039 | +4.19 / -4.12 | 12 |
| fair_10 | 1024 | 48.9% | 45.0% | +356.98 | +0.349 | +4.61 / -3.73 | 13 |
| fair_fav | 1077 | 68.0% | 65.1% | +261.86 | +0.243 | +3.27 / -6.18 | 4 |
| late_favorite | 468 | 85.9% | 87.0% | -63.07 | -0.135 | +1.26 / -8.63 | 3 |
| maker_fav | 551 | 80.0% | 86.3% | -347.50 | -0.631 | +1.34 / -8.55 | 3 |
| momentum | 641 | 66.0% | 62.4% | +200.12 | +0.312 | +3.67 / -6.20 | 4 |
| pct_scalp | 997 | 38.5% | n/a | -196.89 | -0.197 | +1.54 / -1.29 | 11 |
| scalp | 439 | 41.0% | n/a | -115.99 | -0.264 | +0.95 / -1.11 | 15 |
| ALL | 7470 | 55.9% | n/a | -12.34 | -0.002 | +2.96 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
