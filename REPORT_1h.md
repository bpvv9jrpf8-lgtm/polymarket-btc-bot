# BTC 1h paper trading report

Updated: 2026-12-11 20:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 148 | 49.3% | 51.8% | -43.00 | -0.291 | +3.47 / -3.95 | 5 |
| fair_03 | 160 | 48.1% | 46.7% | +15.04 | +0.094 | +4.76 / -4.24 | 14 |
| fair_10 | 141 | 38.3% | 47.0% | -128.89 | -0.914 | +4.37 / -4.19 | 12 |
| fair_fav | 154 | 63.0% | 62.8% | -4.21 | -0.027 | +3.56 / -6.14 | 8 |
| late_favorite | 80 | 83.8% | 85.9% | -18.89 | -0.236 | +1.36 / -8.45 | 2 |
| maker_fav | 104 | 78.8% | 84.9% | -62.50 | -0.601 | +1.50 / -8.42 | 3 |
| momentum | 106 | 51.9% | 60.9% | -100.68 | -0.950 | +3.83 / -6.10 | 6 |
| pct_scalp | 147 | 22.4% | n/a | -64.98 | -0.442 | +1.40 / -0.98 | 21 |
| scalp | 134 | 29.1% | n/a | -40.30 | -0.301 | +0.76 / -0.73 | 10 |
| ALL | 1175 | 49.2% | n/a | -444.68 | -0.378 | +2.95 / -3.60 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
