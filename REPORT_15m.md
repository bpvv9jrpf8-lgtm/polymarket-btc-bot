# BTC 15m paper trading report

Updated: 2026-12-18 21:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 18 | 55.6% | 58.5% | -6.19 | -0.344 | +3.94 / -5.70 | 2 |
| control_random | 1007 | 48.5% | 49.3% | -124.20 | -0.123 | +3.36 / -3.40 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1121 | 50.3% | 49.2% | +71.54 | +0.064 | +4.18 / -4.10 | 12 |
| fair_10 | 970 | 48.5% | 44.9% | +303.22 | +0.313 | +4.60 / -3.72 | 13 |
| fair_fav | 1023 | 68.5% | 65.1% | +299.53 | +0.293 | +3.27 / -6.19 | 4 |
| late_favorite | 436 | 86.7% | 87.1% | -26.58 | -0.061 | +1.26 / -8.64 | 3 |
| maker_fav | 518 | 80.3% | 86.4% | -314.90 | -0.608 | +1.34 / -8.56 | 3 |
| momentum | 610 | 66.1% | 62.4% | +193.01 | +0.316 | +3.66 / -6.19 | 4 |
| pct_scalp | 939 | 39.4% | n/a | -162.00 | -0.173 | +1.55 / -1.29 | 11 |
| scalp | 414 | 41.8% | n/a | -104.02 | -0.251 | +0.96 / -1.12 | 15 |
| ALL | 7058 | 56.3% | n/a | +125.12 | +0.018 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
