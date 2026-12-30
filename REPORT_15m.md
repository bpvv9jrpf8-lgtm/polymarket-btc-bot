# BTC 15m paper trading report

Updated: 2026-12-30 09:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 55.9% | 57.9% | -8.40 | -0.247 | +4.03 / -5.67 | 4 |
| control_random | 1792 | 49.1% | 49.3% | -114.87 | -0.064 | +3.35 / -3.35 | 12 |
| fade | 10 | 20.0% | 22.9% | -3.27 | -0.327 | +7.51 / -2.29 | 5 |
| fair_03 | 1964 | 50.5% | 49.3% | +151.32 | +0.077 | +4.20 / -4.13 | 12 |
| fair_10 | 1711 | 49.9% | 45.0% | +754.34 | +0.441 | +4.62 / -3.71 | 13 |
| fair_fav | 1799 | 68.1% | 64.9% | +512.04 | +0.285 | +3.29 / -6.14 | 5 |
| late_favorite | 817 | 86.2% | 87.0% | -84.81 | -0.104 | +1.26 / -8.63 | 3 |
| maker_fav | 930 | 81.1% | 86.3% | -484.60 | -0.521 | +1.36 / -8.57 | 3 |
| momentum | 1011 | 66.6% | 62.3% | +378.96 | +0.375 | +3.68 / -6.21 | 4 |
| pct_scalp | 1646 | 37.6% | n/a | -379.99 | -0.231 | +1.55 / -1.30 | 14 |
| scalp | 681 | 45.7% | n/a | -63.17 | -0.093 | +1.07 / -1.07 | 15 |
| ALL | 12395 | 56.7% | n/a | +657.56 | +0.053 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
