# BTC 15m paper trading report

Updated: 2026-12-31 08:46 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 55.9% | 57.9% | -8.40 | -0.247 | +4.03 / -5.67 | 4 |
| control_random | 1869 | 49.2% | 49.5% | -113.50 | -0.061 | +3.33 / -3.35 | 12 |
| fade | 11 | 27.3% | 23.2% | +4.09 | +0.372 | +7.46 / -2.29 | 5 |
| fair_03 | 2049 | 50.5% | 49.2% | +171.65 | +0.084 | +4.21 / -4.12 | 12 |
| fair_10 | 1783 | 49.7% | 44.9% | +785.00 | +0.440 | +4.63 / -3.70 | 13 |
| fair_fav | 1875 | 68.1% | 64.8% | +524.54 | +0.280 | +3.30 / -6.14 | 5 |
| late_favorite | 850 | 86.2% | 87.0% | -85.53 | -0.101 | +1.26 / -8.64 | 3 |
| maker_fav | 971 | 81.2% | 86.3% | -498.70 | -0.514 | +1.36 / -8.58 | 3 |
| momentum | 1048 | 66.3% | 62.3% | +375.67 | +0.358 | +3.68 / -6.19 | 4 |
| pct_scalp | 1713 | 37.5% | n/a | -400.74 | -0.234 | +1.55 / -1.30 | 14 |
| scalp | 710 | 46.1% | n/a | -61.20 | -0.086 | +1.07 / -1.07 | 15 |
| ALL | 12913 | 56.7% | n/a | +692.89 | +0.054 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
