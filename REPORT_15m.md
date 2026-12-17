# BTC 15m paper trading report

Updated: 2026-12-17 10:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 13 | 61.5% | 60.2% | +1.16 | +0.089 | +3.71 / -5.71 | 2 |
| control_random | 919 | 48.9% | 49.8% | -116.97 | -0.127 | +3.29 / -3.40 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1020 | 49.9% | 49.3% | +16.61 | +0.016 | +4.18 / -4.13 | 12 |
| fair_10 | 891 | 48.4% | 45.0% | +259.96 | +0.292 | +4.57 / -3.72 | 13 |
| fair_fav | 929 | 68.0% | 65.1% | +234.63 | +0.253 | +3.28 / -6.20 | 4 |
| late_favorite | 399 | 87.5% | 87.1% | +6.57 | +0.016 | +1.26 / -8.65 | 2 |
| maker_fav | 475 | 80.8% | 86.4% | -263.90 | -0.556 | +1.34 / -8.55 | 3 |
| momentum | 555 | 65.9% | 62.5% | +164.69 | +0.297 | +3.65 / -6.19 | 4 |
| pct_scalp | 861 | 40.1% | n/a | -133.14 | -0.155 | +1.56 / -1.30 | 11 |
| scalp | 380 | 42.1% | n/a | -97.15 | -0.256 | +0.96 / -1.14 | 15 |
| ALL | 6444 | 56.4% | n/a | +68.19 | +0.011 | +2.94 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
