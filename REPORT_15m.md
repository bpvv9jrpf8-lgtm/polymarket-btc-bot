# BTC 15m paper trading report

Updated: 2026-12-11 20:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 66.7% | 61.2% | +4.46 | +0.495 | +3.77 / -6.05 | 1 |
| control_random | 546 | 49.6% | 50.8% | -83.52 | -0.153 | +3.27 / -3.53 | 12 |
| fair_03 | 609 | 48.4% | 48.9% | -57.69 | -0.095 | +4.23 / -4.16 | 12 |
| fair_10 | 531 | 48.2% | 45.1% | +143.02 | +0.269 | +4.60 / -3.76 | 12 |
| fair_fav | 554 | 67.5% | 65.5% | +86.71 | +0.157 | +3.25 / -6.28 | 4 |
| late_favorite | 238 | 88.7% | 87.2% | +29.24 | +0.123 | +1.24 / -8.59 | 2 |
| maker_fav | 270 | 78.9% | 86.2% | -198.50 | -0.735 | +1.35 / -8.53 | 2 |
| momentum | 366 | 65.6% | 61.9% | +115.21 | +0.315 | +3.69 / -6.10 | 4 |
| pct_scalp | 514 | 39.7% | n/a | -92.29 | -0.180 | +1.59 / -1.35 | 11 |
| scalp | 231 | 39.0% | n/a | -79.69 | -0.345 | +0.93 / -1.16 | 15 |
| ALL | 3868 | 55.8% | n/a | -133.04 | -0.034 | +2.96 / -3.82 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
