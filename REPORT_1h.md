# BTC 1h paper trading report

Updated: 2026-12-10 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| control_random | 131 | 51.1% | 52.6% | -24.64 | -0.188 | +3.47 / -4.01 | 5 |
| fair_03 | 142 | 47.2% | 45.3% | +20.67 | +0.146 | +4.90 / -4.11 | 14 |
| fair_10 | 127 | 37.8% | 46.6% | -117.73 | -0.927 | +4.39 / -4.16 | 12 |
| fair_fav | 136 | 64.0% | 62.8% | +9.54 | +0.070 | +3.57 / -6.14 | 8 |
| late_favorite | 73 | 83.6% | 85.7% | -17.73 | -0.243 | +1.38 / -8.47 | 2 |
| maker_fav | 93 | 77.4% | 84.8% | -68.80 | -0.740 | +1.50 / -8.42 | 3 |
| momentum | 91 | 49.5% | 60.8% | -108.05 | -1.187 | +3.85 / -6.12 | 6 |
| pct_scalp | 130 | 23.8% | n/a | -53.32 | -0.410 | +1.40 / -0.98 | 21 |
| scalp | 120 | 28.3% | n/a | -37.63 | -0.314 | +0.79 / -0.75 | 10 |
| ALL | 1043 | 49.1% | n/a | -397.69 | -0.381 | +2.96 / -3.61 | 8 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
