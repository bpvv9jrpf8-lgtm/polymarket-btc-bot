# BTC 1h paper trading report

Updated: 2026-12-12 02:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 152 | 50.7% | 52.7% | -37.40 | -0.246 | +3.37 / -3.95 | 5 |
| fair_03 | 165 | 47.3% | 46.6% | +3.64 | +0.022 | +4.75 / -4.22 | 14 |
| fair_10 | 145 | 39.3% | 47.2% | -120.38 | -0.830 | +4.33 / -4.17 | 12 |
| fair_fav | 159 | 63.5% | 63.1% | -0.70 | -0.004 | +3.54 / -6.17 | 8 |
| late_favorite | 82 | 84.1% | 86.0% | -17.13 | -0.209 | +1.34 / -8.45 | 2 |
| maker_fav | 108 | 79.6% | 84.9% | -57.20 | -0.530 | +1.49 / -8.42 | 3 |
| momentum | 108 | 51.9% | 61.0% | -104.18 | -0.965 | +3.82 / -6.11 | 6 |
| pct_scalp | 151 | 23.2% | n/a | -64.24 | -0.425 | +1.40 / -0.98 | 21 |
| scalp | 137 | 29.9% | n/a | -39.19 | -0.286 | +0.76 / -0.73 | 10 |
| ALL | 1208 | 49.8% | n/a | -433.02 | -0.358 | +2.92 / -3.60 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
