# BTC 15m paper trading report

Updated: 2026-12-06 15:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 75.0% | 58.8% | +6.30 | +1.575 | +4.02 / -5.75 | 1 |
| control_random | 227 | 52.4% | 51.2% | +20.55 | +0.091 | +3.25 / -3.39 | 6 |
| fair_03 | 259 | 45.9% | 46.1% | -14.69 | -0.057 | +4.45 / -3.89 | 11 |
| fair_10 | 224 | 46.0% | 42.3% | +72.33 | +0.323 | +4.82 / -3.51 | 12 |
| fair_fav | 223 | 64.6% | 66.2% | -47.01 | -0.211 | +3.11 / -6.26 | 4 |
| late_favorite | 95 | 87.4% | 87.1% | +0.21 | +0.002 | +1.24 / -8.58 | 1 |
| maker_fav | 106 | 79.2% | 86.5% | -76.50 | -0.722 | +1.33 / -8.57 | 2 |
| momentum | 147 | 61.9% | 61.1% | +4.81 | +0.033 | +3.77 / -6.05 | 4 |
| pct_scalp | 215 | 47.0% | n/a | +10.31 | +0.048 | +1.61 / -1.33 | 8 |
| scalp | 94 | 47.9% | n/a | -19.31 | -0.205 | +0.81 / -1.13 | 10 |
| ALL | 1594 | 56.0% | n/a | -43.01 | -0.027 | +2.95 / -3.81 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
