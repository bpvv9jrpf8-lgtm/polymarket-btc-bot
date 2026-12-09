# BTC 15m paper trading report

Updated: 2026-12-09 17:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 71.4% | 61.0% | +6.96 | +0.994 | +3.81 / -6.05 | 1 |
| control_random | 416 | 51.4% | 51.6% | -21.04 | -0.051 | +3.23 / -3.53 | 12 |
| fair_03 | 467 | 48.8% | 48.4% | -0.79 | -0.002 | +4.29 / -4.09 | 11 |
| fair_10 | 409 | 46.2% | 44.4% | +56.90 | +0.139 | +4.60 / -3.69 | 12 |
| fair_fav | 418 | 66.3% | 65.6% | +8.63 | +0.021 | +3.22 / -6.27 | 4 |
| late_favorite | 173 | 88.4% | 87.1% | +18.51 | +0.107 | +1.24 / -8.56 | 1 |
| maker_fav | 198 | 78.8% | 86.2% | -146.10 | -0.738 | +1.35 / -8.51 | 2 |
| momentum | 279 | 62.7% | 61.8% | +12.68 | +0.045 | +3.70 / -6.10 | 4 |
| pct_scalp | 391 | 40.7% | n/a | -64.09 | -0.164 | +1.59 / -1.37 | 11 |
| scalp | 177 | 37.9% | n/a | -56.86 | -0.321 | +0.92 / -1.08 | 10 |
| ALL | 2935 | 55.3% | n/a | -185.19 | -0.063 | +2.97 / -3.81 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
