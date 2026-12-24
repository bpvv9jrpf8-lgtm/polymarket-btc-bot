# BTC 15m paper trading report

Updated: 2026-12-24 20:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 61.5% | 58.8% | +5.91 | +0.227 | +4.01 / -5.82 | 3 |
| control_random | 1409 | 49.4% | 48.9% | +13.55 | +0.010 | +3.42 / -3.32 | 12 |
| fade | 5 | 0.0% | 22.6% | -11.48 | -2.296 | +0.00 / -2.30 | 5 |
| fair_03 | 1553 | 50.0% | 49.4% | +25.64 | +0.017 | +4.19 / -4.15 | 12 |
| fair_10 | 1346 | 49.0% | 45.0% | +474.29 | +0.352 | +4.62 / -3.74 | 13 |
| fair_fav | 1422 | 68.1% | 65.0% | +373.49 | +0.263 | +3.28 / -6.16 | 4 |
| late_favorite | 640 | 86.1% | 87.0% | -74.44 | -0.116 | +1.26 / -8.64 | 3 |
| maker_fav | 730 | 80.5% | 86.4% | -424.80 | -0.582 | +1.35 / -8.57 | 3 |
| momentum | 836 | 66.3% | 62.2% | +296.83 | +0.355 | +3.69 / -6.19 | 4 |
| pct_scalp | 1310 | 38.5% | n/a | -249.06 | -0.190 | +1.55 / -1.28 | 11 |
| scalp | 558 | 42.3% | n/a | -108.27 | -0.194 | +1.01 / -1.08 | 15 |
| ALL | 9835 | 56.4% | n/a | +321.66 | +0.033 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
