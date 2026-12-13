# BTC 15m paper trading report

Updated: 2026-12-13 06:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 70.0% | 61.4% | +8.11 | +0.811 | +3.75 / -6.05 | 1 |
| control_random | 644 | 49.1% | 50.0% | -81.34 | -0.126 | +3.30 / -3.43 | 12 |
| fade | 1 | 0.0% | 23.0% | -2.34 | -2.337 | +0.00 / -2.34 | 1 |
| fair_03 | 716 | 49.3% | 49.4% | -37.64 | -0.053 | +4.17 / -4.16 | 12 |
| fair_10 | 630 | 48.9% | 45.6% | +178.79 | +0.284 | +4.52 / -3.77 | 12 |
| fair_fav | 653 | 68.3% | 65.4% | +163.22 | +0.250 | +3.26 / -6.23 | 4 |
| late_favorite | 282 | 89.0% | 87.3% | +42.46 | +0.151 | +1.23 / -8.62 | 2 |
| maker_fav | 321 | 81.0% | 86.2% | -168.50 | -0.525 | +1.35 / -8.53 | 2 |
| momentum | 408 | 66.9% | 62.2% | +174.11 | +0.427 | +3.67 / -6.14 | 4 |
| pct_scalp | 606 | 39.3% | n/a | -112.81 | -0.186 | +1.58 / -1.33 | 11 |
| scalp | 270 | 39.6% | n/a | -82.54 | -0.306 | +0.94 / -1.13 | 15 |
| ALL | 4541 | 56.4% | n/a | +81.53 | +0.018 | +2.94 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
