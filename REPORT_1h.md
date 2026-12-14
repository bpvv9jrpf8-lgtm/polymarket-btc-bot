# BTC 1h paper trading report

Updated: 2026-12-14 05:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 187 | 49.7% | 52.6% | -60.99 | -0.326 | +3.19 / -3.81 | 5 |
| fair_03 | 206 | 46.6% | 46.8% | -14.31 | -0.069 | +4.66 / -4.19 | 14 |
| fair_10 | 181 | 38.7% | 46.0% | -139.54 | -0.771 | +4.22 / -3.92 | 12 |
| fair_fav | 196 | 64.3% | 63.4% | +8.84 | +0.045 | +3.48 / -6.14 | 8 |
| late_favorite | 103 | 87.4% | 86.1% | +10.77 | +0.105 | +1.34 / -8.45 | 2 |
| maker_fav | 131 | 81.7% | 85.0% | -43.10 | -0.329 | +1.49 / -8.42 | 3 |
| momentum | 133 | 55.6% | 61.2% | -81.08 | -0.610 | +3.76 / -6.09 | 6 |
| pct_scalp | 187 | 25.7% | n/a | -71.04 | -0.380 | +1.35 / -0.98 | 21 |
| scalp | 165 | 27.9% | n/a | -53.37 | -0.323 | +0.75 / -0.74 | 12 |
| ALL | 1490 | 50.4% | n/a | -440.08 | -0.295 | +2.85 / -3.49 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
