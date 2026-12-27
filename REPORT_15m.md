# BTC 15m paper trading report

Updated: 2026-12-27 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 30 | 56.7% | 58.1% | -5.69 | -0.190 | +4.00 / -5.67 | 3 |
| control_random | 1593 | 49.4% | 49.3% | -36.17 | -0.023 | +3.39 / -3.36 | 12 |
| fade | 8 | 12.5% | 22.5% | -8.29 | -1.036 | +7.46 / -2.25 | 5 |
| fair_03 | 1749 | 49.9% | 49.3% | +19.85 | +0.011 | +4.20 / -4.16 | 12 |
| fair_10 | 1528 | 49.1% | 45.0% | +565.79 | +0.370 | +4.63 / -3.74 | 13 |
| fair_fav | 1601 | 67.8% | 64.9% | +385.45 | +0.241 | +3.28 / -6.15 | 5 |
| late_favorite | 722 | 85.7% | 87.0% | -104.72 | -0.145 | +1.27 / -8.62 | 3 |
| maker_fav | 821 | 80.3% | 86.3% | -498.60 | -0.607 | +1.35 / -8.57 | 3 |
| momentum | 920 | 66.0% | 62.4% | +288.84 | +0.314 | +3.67 / -6.20 | 4 |
| pct_scalp | 1472 | 37.8% | n/a | -316.55 | -0.215 | +1.55 / -1.29 | 12 |
| scalp | 620 | 44.4% | n/a | -84.97 | -0.137 | +1.04 / -1.08 | 15 |
| ALL | 11064 | 56.3% | n/a | +204.93 | +0.019 | +2.97 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
