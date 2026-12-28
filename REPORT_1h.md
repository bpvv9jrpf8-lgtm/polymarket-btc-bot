# BTC 1h paper trading report

Updated: 2026-12-28 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 8 | 87.5% | 59.8% | +21.80 | +2.726 | +3.91 / -5.55 | 1 |
| control_random | 445 | 51.5% | 50.8% | +15.50 | +0.035 | +3.29 / -3.41 | 9 |
| fair_03 | 479 | 44.3% | 45.7% | -91.09 | -0.190 | +4.70 / -4.08 | 15 |
| fair_10 | 417 | 45.1% | 44.9% | -11.67 | -0.028 | +4.32 / -3.60 | 12 |
| fair_fav | 450 | 61.8% | 63.0% | -75.31 | -0.167 | +3.47 / -6.04 | 8 |
| late_favorite | 238 | 87.4% | 86.1% | +25.45 | +0.107 | +1.33 / -8.36 | 2 |
| maker_fav | 319 | 84.0% | 85.0% | -30.30 | -0.095 | +1.49 / -8.42 | 3 |
| momentum | 301 | 58.1% | 61.5% | -117.22 | -0.389 | +3.74 / -6.13 | 7 |
| pct_scalp | 427 | 29.0% | n/a | -128.49 | -0.301 | +1.35 / -0.98 | 25 |
| scalp | 375 | 32.8% | n/a | -96.98 | -0.259 | +0.72 / -0.74 | 12 |
| ALL | 3459 | 52.4% | n/a | -488.31 | -0.141 | +2.84 / -3.42 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
