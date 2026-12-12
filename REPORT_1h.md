# BTC 1h paper trading report

Updated: 2026-12-12 13:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 161 | 49.7% | 52.2% | -46.93 | -0.291 | +3.34 / -3.88 | 5 |
| fair_03 | 174 | 47.1% | 47.1% | -7.69 | -0.044 | +4.71 / -4.28 | 14 |
| fair_10 | 152 | 40.1% | 47.2% | -114.46 | -0.753 | +4.29 / -4.13 | 12 |
| fair_fav | 168 | 63.7% | 63.1% | +2.17 | +0.013 | +3.54 / -6.18 | 8 |
| late_favorite | 89 | 85.4% | 86.1% | -8.09 | -0.091 | +1.34 / -8.45 | 2 |
| maker_fav | 115 | 80.9% | 84.9% | -46.90 | -0.408 | +1.49 / -8.42 | 3 |
| momentum | 116 | 53.4% | 61.0% | -93.37 | -0.805 | +3.83 / -6.13 | 6 |
| pct_scalp | 160 | 23.8% | n/a | -65.83 | -0.411 | +1.38 / -0.97 | 21 |
| scalp | 144 | 29.9% | n/a | -42.19 | -0.293 | +0.75 / -0.74 | 10 |
| ALL | 1280 | 50.2% | n/a | -419.54 | -0.328 | +2.89 / -3.58 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
