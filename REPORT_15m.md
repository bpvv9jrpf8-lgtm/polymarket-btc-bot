# BTC 15m paper trading report

Updated: 2026-12-23 21:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 61.5% | 58.8% | +5.91 | +0.227 | +4.01 / -5.82 | 3 |
| control_random | 1353 | 49.3% | 49.1% | -26.64 | -0.020 | +3.39 / -3.33 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1489 | 49.7% | 49.3% | -5.56 | -0.004 | +4.19 / -4.14 | 12 |
| fair_10 | 1288 | 48.4% | 44.8% | +404.44 | +0.314 | +4.63 / -3.73 | 13 |
| fair_fav | 1362 | 68.1% | 65.0% | +366.68 | +0.269 | +3.27 / -6.15 | 4 |
| late_favorite | 611 | 85.6% | 87.0% | -99.50 | -0.163 | +1.26 / -8.64 | 3 |
| maker_fav | 701 | 80.2% | 86.4% | -433.60 | -0.619 | +1.35 / -8.57 | 3 |
| momentum | 798 | 66.0% | 62.2% | +264.25 | +0.331 | +3.67 / -6.17 | 4 |
| pct_scalp | 1256 | 38.7% | n/a | -233.07 | -0.186 | +1.55 / -1.28 | 11 |
| scalp | 541 | 42.0% | n/a | -115.85 | -0.214 | +0.98 / -1.08 | 15 |
| ALL | 9429 | 56.2% | n/a | +118.01 | +0.013 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
