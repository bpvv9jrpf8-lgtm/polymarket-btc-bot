# BTC 15m paper trading report

Updated: 2026-12-28 17:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 30 | 56.7% | 58.1% | -5.69 | -0.190 | +4.00 / -5.67 | 3 |
| control_random | 1649 | 49.7% | 49.4% | -17.90 | -0.011 | +3.38 / -3.36 | 12 |
| fade | 8 | 12.5% | 22.5% | -8.29 | -1.036 | +7.46 / -2.25 | 5 |
| fair_03 | 1814 | 50.2% | 49.3% | +86.57 | +0.048 | +4.19 / -4.14 | 12 |
| fair_10 | 1581 | 49.4% | 45.0% | +621.80 | +0.393 | +4.62 / -3.73 | 13 |
| fair_fav | 1659 | 68.2% | 65.0% | +459.56 | +0.277 | +3.28 / -6.15 | 5 |
| late_favorite | 753 | 85.9% | 87.0% | -95.24 | -0.126 | +1.27 / -8.63 | 3 |
| maker_fav | 850 | 80.5% | 86.3% | -496.00 | -0.584 | +1.36 / -8.57 | 3 |
| momentum | 946 | 66.4% | 62.3% | +338.38 | +0.358 | +3.68 / -6.20 | 4 |
| pct_scalp | 1520 | 37.9% | n/a | -325.35 | -0.214 | +1.55 / -1.29 | 12 |
| scalp | 634 | 44.8% | n/a | -78.07 | -0.123 | +1.05 / -1.07 | 15 |
| ALL | 11444 | 56.6% | n/a | +479.78 | +0.042 | +2.97 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
