# BTC 15m paper trading report

Updated: 2026-12-29 16:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 32 | 53.1% | 57.9% | -16.99 | -0.531 | +4.00 / -5.67 | 4 |
| control_random | 1734 | 49.1% | 49.3% | -92.02 | -0.053 | +3.36 / -3.35 | 12 |
| fade | 9 | 22.2% | 22.7% | -0.73 | -0.081 | +7.51 / -2.25 | 5 |
| fair_03 | 1900 | 50.4% | 49.3% | +122.85 | +0.065 | +4.20 / -4.14 | 12 |
| fair_10 | 1655 | 50.0% | 45.1% | +739.85 | +0.447 | +4.62 / -3.72 | 13 |
| fair_fav | 1739 | 67.9% | 64.9% | +445.80 | +0.256 | +3.28 / -6.15 | 5 |
| late_favorite | 795 | 86.0% | 87.0% | -93.99 | -0.118 | +1.26 / -8.63 | 3 |
| maker_fav | 900 | 80.8% | 86.3% | -494.70 | -0.550 | +1.36 / -8.57 | 3 |
| momentum | 988 | 66.4% | 62.4% | +351.97 | +0.356 | +3.67 / -6.20 | 4 |
| pct_scalp | 1593 | 37.4% | n/a | -373.26 | -0.234 | +1.55 / -1.30 | 12 |
| scalp | 663 | 45.6% | n/a | -62.69 | -0.095 | +1.08 / -1.07 | 15 |
| ALL | 12008 | 56.6% | n/a | +526.08 | +0.044 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
