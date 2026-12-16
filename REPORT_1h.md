# BTC 1h paper trading report

Updated: 2026-12-16 17:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 225 | 50.2% | 51.9% | -45.70 | -0.203 | +3.21 / -3.64 | 5 |
| fair_03 | 245 | 45.7% | 46.3% | -26.05 | -0.106 | +4.67 / -4.13 | 14 |
| fair_10 | 215 | 39.1% | 44.3% | -120.72 | -0.561 | +4.33 / -3.70 | 12 |
| fair_fav | 231 | 65.4% | 63.4% | +36.03 | +0.156 | +3.48 / -6.13 | 8 |
| late_favorite | 118 | 88.1% | 86.2% | +20.02 | +0.170 | +1.33 / -8.43 | 2 |
| maker_fav | 157 | 82.8% | 85.0% | -34.30 | -0.218 | +1.48 / -8.41 | 3 |
| momentum | 159 | 57.2% | 61.2% | -71.54 | -0.450 | +3.75 / -6.07 | 6 |
| pct_scalp | 221 | 25.3% | n/a | -82.27 | -0.372 | +1.36 / -0.96 | 21 |
| scalp | 194 | 32.5% | n/a | -50.37 | -0.260 | +0.73 / -0.73 | 12 |
| ALL | 1766 | 51.2% | n/a | -371.15 | -0.210 | +2.84 / -3.42 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
