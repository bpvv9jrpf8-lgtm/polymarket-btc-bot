# BTC 1h paper trading report

Updated: 2026-12-07 08:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 67 | 50.7% | 54.8% | -29.59 | -0.442 | +3.19 / -4.18 | 4 |
| fair_03 | 72 | 45.8% | 42.8% | +18.22 | +0.253 | +5.09 / -3.84 | 5 |
| fair_10 | 64 | 35.9% | 43.1% | -48.54 | -0.758 | +4.23 / -3.56 | 7 |
| fair_fav | 68 | 69.1% | 62.9% | +39.06 | +0.574 | +3.59 / -6.18 | 3 |
| late_favorite | 32 | 84.4% | 86.2% | -6.48 | -0.203 | +1.33 / -8.47 | 2 |
| maker_fav | 46 | 82.6% | 85.4% | -12.90 | -0.280 | +1.44 / -8.46 | 2 |
| momentum | 42 | 61.9% | 61.3% | +0.45 | +0.011 | +3.77 / -6.11 | 2 |
| pct_scalp | 68 | 27.9% | n/a | -19.75 | -0.290 | +1.44 / -0.96 | 9 |
| scalp | 61 | 26.2% | n/a | -23.97 | -0.393 | +0.83 / -0.83 | 7 |
| ALL | 520 | 50.6% | n/a | -83.48 | -0.161 | +2.94 / -3.33 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
