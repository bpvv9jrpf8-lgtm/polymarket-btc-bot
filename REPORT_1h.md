# BTC 1h paper trading report

Updated: 2026-12-13 06:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 174 | 50.0% | 53.1% | -59.87 | -0.344 | +3.17 / -3.86 | 5 |
| fair_03 | 188 | 46.8% | 46.9% | -9.89 | -0.053 | +4.68 / -4.21 | 14 |
| fair_10 | 166 | 39.2% | 46.3% | -126.15 | -0.760 | +4.24 / -3.98 | 12 |
| fair_fav | 180 | 64.4% | 63.2% | +13.73 | +0.076 | +3.53 / -6.18 | 8 |
| late_favorite | 97 | 86.6% | 86.1% | +2.91 | +0.030 | +1.34 / -8.45 | 2 |
| maker_fav | 124 | 81.5% | 85.0% | -44.20 | -0.356 | +1.48 / -8.43 | 3 |
| momentum | 123 | 55.3% | 61.2% | -78.21 | -0.636 | +3.81 / -6.13 | 6 |
| pct_scalp | 171 | 25.7% | n/a | -64.46 | -0.377 | +1.36 / -0.98 | 21 |
| scalp | 152 | 28.3% | n/a | -47.08 | -0.310 | +0.75 / -0.73 | 10 |
| ALL | 1376 | 50.7% | n/a | -409.46 | -0.298 | +2.85 / -3.53 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
