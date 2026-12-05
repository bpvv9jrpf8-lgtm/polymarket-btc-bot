# BTC 1h paper trading report

Updated: 2026-12-05 00:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 24 | 54.2% | 53.5% | +0.68 | +0.028 | +4.20 / -4.90 | 3 |
| fair_03 | 28 | 42.9% | 39.8% | +7.25 | +0.259 | +5.71 / -3.83 | 5 |
| fair_10 | 26 | 38.5% | 45.8% | -20.30 | -0.781 | +4.55 / -4.11 | 7 |
| fair_fav | 27 | 59.3% | 65.1% | -17.01 | -0.630 | +3.44 / -6.55 | 3 |
| late_favorite | 13 | 61.5% | 85.9% | -32.02 | -2.463 | +1.29 / -8.47 | 2 |
| maker_fav | 17 | 58.8% | 85.9% | -46.10 | -2.712 | +1.34 / -8.50 | 2 |
| momentum | 15 | 60.0% | 60.5% | -1.54 | -0.103 | +3.84 / -6.02 | 2 |
| pct_scalp | 27 | 25.9% | n/a | -8.87 | -0.329 | +1.40 / -0.93 | 9 |
| scalp | 24 | 16.7% | n/a | -11.00 | -0.458 | +1.10 / -0.77 | 7 |
| ALL | 201 | 44.3% | n/a | -128.90 | -0.641 | +3.33 / -3.79 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
