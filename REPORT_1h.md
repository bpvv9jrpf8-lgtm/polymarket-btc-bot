# BTC 1h paper trading report

Updated: 2026-12-31 14:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 77.8% | 58.2% | +17.15 | +1.906 | +3.91 / -5.10 | 1 |
| control_random | 494 | 51.0% | 50.5% | +7.69 | +0.016 | +3.27 / -3.38 | 9 |
| fair_03 | 531 | 45.8% | 46.0% | -36.33 | -0.068 | +4.66 / -4.06 | 15 |
| fair_10 | 463 | 45.6% | 44.7% | +22.51 | +0.049 | +4.33 / -3.53 | 12 |
| fair_fav | 499 | 62.7% | 63.1% | -39.77 | -0.080 | +3.46 / -6.04 | 8 |
| late_favorite | 270 | 87.4% | 86.0% | +31.62 | +0.117 | +1.34 / -8.38 | 2 |
| maker_fav | 354 | 83.6% | 85.0% | -48.20 | -0.136 | +1.49 / -8.43 | 3 |
| momentum | 338 | 60.1% | 61.9% | -77.36 | -0.229 | +3.71 / -6.15 | 7 |
| pct_scalp | 475 | 28.6% | n/a | -148.71 | -0.313 | +1.35 / -0.98 | 25 |
| scalp | 421 | 33.3% | n/a | -104.72 | -0.249 | +0.73 / -0.74 | 12 |
| ALL | 3854 | 52.9% | n/a | -376.12 | -0.098 | +2.84 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
