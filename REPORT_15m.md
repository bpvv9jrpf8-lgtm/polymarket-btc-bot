# BTC 15m paper trading report

Updated: 2026-12-06 21:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 75.0% | 58.8% | +6.30 | +1.575 | +4.02 / -5.75 | 1 |
| control_random | 247 | 53.8% | 52.1% | +35.24 | +0.143 | +3.18 / -3.40 | 6 |
| fair_03 | 281 | 46.6% | 46.7% | -15.07 | -0.054 | +4.35 / -3.90 | 11 |
| fair_10 | 242 | 46.7% | 42.6% | +87.85 | +0.363 | +4.78 / -3.50 | 12 |
| fair_fav | 243 | 65.8% | 66.5% | -27.25 | -0.112 | +3.09 / -6.28 | 4 |
| late_favorite | 105 | 88.6% | 87.1% | +12.88 | +0.123 | +1.24 / -8.58 | 1 |
| maker_fav | 122 | 81.1% | 86.3% | -63.00 | -0.516 | +1.35 / -8.56 | 2 |
| momentum | 155 | 61.9% | 61.2% | +3.92 | +0.025 | +3.76 / -6.05 | 4 |
| pct_scalp | 229 | 45.4% | n/a | -3.31 | -0.014 | +1.61 / -1.36 | 8 |
| scalp | 99 | 47.5% | n/a | -19.27 | -0.195 | +0.85 / -1.14 | 10 |
| ALL | 1727 | 56.7% | n/a | +18.29 | +0.011 | +2.92 / -3.79 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
