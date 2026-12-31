# BTC 15m paper trading report

Updated: 2026-12-31 03:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 55.9% | 57.9% | -8.40 | -0.247 | +4.03 / -5.67 | 4 |
| control_random | 1852 | 49.2% | 49.4% | -92.27 | -0.050 | +3.34 / -3.34 | 12 |
| fade | 11 | 27.3% | 23.2% | +4.09 | +0.372 | +7.46 / -2.29 | 5 |
| fair_03 | 2027 | 50.4% | 49.3% | +144.76 | +0.071 | +4.21 / -4.13 | 12 |
| fair_10 | 1766 | 49.8% | 44.9% | +791.07 | +0.448 | +4.63 / -3.71 | 13 |
| fair_fav | 1857 | 68.0% | 64.8% | +504.42 | +0.272 | +3.29 / -6.14 | 5 |
| late_favorite | 844 | 86.1% | 87.0% | -91.72 | -0.109 | +1.26 / -8.64 | 3 |
| maker_fav | 960 | 81.1% | 86.3% | -494.20 | -0.515 | +1.36 / -8.57 | 3 |
| momentum | 1042 | 66.3% | 62.3% | +373.15 | +0.358 | +3.68 / -6.19 | 4 |
| pct_scalp | 1699 | 37.4% | n/a | -401.05 | -0.236 | +1.55 / -1.30 | 14 |
| scalp | 705 | 46.0% | n/a | -61.53 | -0.087 | +1.07 / -1.07 | 15 |
| ALL | 12797 | 56.7% | n/a | +668.33 | +0.052 | +2.97 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
