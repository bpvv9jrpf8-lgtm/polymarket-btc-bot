# BTC 15m paper trading report

Updated: 2026-12-08 07:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 75.0% | 58.8% | +6.30 | +1.575 | +4.02 / -5.75 | 1 |
| control_random | 341 | 51.9% | 51.4% | +3.94 | +0.012 | +3.23 / -3.46 | 12 |
| fair_03 | 381 | 46.5% | 47.1% | -39.77 | -0.104 | +4.35 / -3.97 | 11 |
| fair_10 | 332 | 45.8% | 43.3% | +67.37 | +0.203 | +4.72 / -3.61 | 12 |
| fair_fav | 335 | 65.7% | 65.6% | -11.84 | -0.035 | +3.19 / -6.21 | 4 |
| late_favorite | 143 | 88.1% | 87.0% | +12.08 | +0.084 | +1.25 / -8.53 | 1 |
| maker_fav | 162 | 79.6% | 86.4% | -109.20 | -0.674 | +1.34 / -8.55 | 2 |
| momentum | 224 | 62.5% | 61.6% | +9.52 | +0.042 | +3.73 / -6.10 | 4 |
| pct_scalp | 315 | 41.9% | n/a | -35.61 | -0.113 | +1.60 / -1.35 | 11 |
| scalp | 142 | 40.1% | n/a | -39.72 | -0.280 | +0.90 / -1.07 | 10 |
| ALL | 2379 | 55.2% | n/a | -136.93 | -0.058 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
