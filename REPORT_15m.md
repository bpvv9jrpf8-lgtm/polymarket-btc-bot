# BTC 15m paper trading report

Updated: 2026-12-29 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 33 | 54.5% | 57.8% | -12.45 | -0.377 | +4.03 / -5.67 | 4 |
| control_random | 1754 | 49.0% | 49.3% | -120.45 | -0.069 | +3.36 / -3.36 | 12 |
| fade | 10 | 20.0% | 22.9% | -3.27 | -0.327 | +7.51 / -2.29 | 5 |
| fair_03 | 1922 | 50.6% | 49.4% | +144.72 | +0.075 | +4.19 / -4.14 | 12 |
| fair_10 | 1675 | 50.0% | 45.1% | +753.33 | +0.450 | +4.62 / -3.72 | 13 |
| fair_fav | 1761 | 68.0% | 64.8% | +472.55 | +0.268 | +3.29 / -6.14 | 5 |
| late_favorite | 802 | 85.9% | 87.0% | -103.67 | -0.129 | +1.26 / -8.63 | 3 |
| maker_fav | 910 | 80.8% | 86.3% | -501.90 | -0.552 | +1.36 / -8.57 | 3 |
| momentum | 997 | 66.4% | 62.3% | +356.53 | +0.358 | +3.68 / -6.20 | 4 |
| pct_scalp | 1612 | 37.2% | n/a | -388.83 | -0.241 | +1.55 / -1.30 | 14 |
| scalp | 672 | 45.7% | n/a | -61.34 | -0.091 | +1.07 / -1.07 | 15 |
| ALL | 12148 | 56.6% | n/a | +535.22 | +0.044 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
