# BTC 15m paper trading report

Updated: 2026-12-05 05:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.5% | +7.20 | +3.602 | +3.60 / +0.00 | 0 |
| control_random | 129 | 53.5% | 51.0% | +27.54 | +0.213 | +2.87 / -2.84 | 5 |
| fair_03 | 150 | 48.7% | 47.6% | +10.12 | +0.067 | +4.26 / -3.90 | 11 |
| fair_10 | 130 | 46.2% | 42.5% | +42.56 | +0.327 | +4.63 / -3.36 | 12 |
| fair_fav | 127 | 66.9% | 65.9% | +7.49 | +0.059 | +3.15 / -6.19 | 4 |
| late_favorite | 52 | 84.6% | 88.0% | -18.83 | -0.362 | +1.14 / -8.63 | 1 |
| maker_fav | 59 | 81.4% | 86.5% | -30.20 | -0.512 | +1.33 / -8.56 | 1 |
| momentum | 79 | 65.8% | 61.1% | +33.27 | +0.421 | +3.84 / -6.17 | 2 |
| pct_scalp | 128 | 46.1% | n/a | +4.90 | +0.038 | +1.63 / -1.33 | 7 |
| scalp | 55 | 47.3% | n/a | -11.29 | -0.205 | +0.83 / -1.14 | 10 |
| ALL | 911 | 56.9% | n/a | +72.76 | +0.080 | +2.88 / -3.61 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
