# BTC 1h paper trading report

Updated: 2026-12-08 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 93 | 53.8% | 54.2% | -7.59 | -0.082 | +3.33 / -4.05 | 4 |
| fair_03 | 100 | 43.0% | 43.4% | -8.15 | -0.081 | +5.14 / -4.02 | 14 |
| fair_10 | 88 | 34.1% | 44.0% | -90.68 | -1.030 | +4.38 / -3.83 | 12 |
| fair_fav | 96 | 63.5% | 63.0% | +0.90 | +0.009 | +3.52 / -6.10 | 8 |
| late_favorite | 50 | 82.0% | 86.0% | -21.43 | -0.429 | +1.33 / -8.45 | 2 |
| maker_fav | 65 | 78.5% | 85.1% | -43.10 | -0.663 | +1.48 / -8.46 | 3 |
| momentum | 62 | 58.1% | 61.0% | -21.33 | -0.344 | +3.81 / -6.09 | 4 |
| pct_scalp | 93 | 23.7% | n/a | -36.71 | -0.395 | +1.42 / -0.96 | 16 |
| scalp | 85 | 25.9% | n/a | -31.25 | -0.368 | +0.78 / -0.77 | 10 |
| ALL | 732 | 48.6% | n/a | -259.34 | -0.354 | +2.95 / -3.48 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
