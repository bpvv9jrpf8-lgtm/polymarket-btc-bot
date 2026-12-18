# BTC 1h paper trading report

Updated: 2026-12-18 15:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 259 | 51.4% | 51.9% | -22.82 | -0.088 | +3.24 / -3.60 | 5 |
| fair_03 | 282 | 46.1% | 45.8% | -3.46 | -0.012 | +4.76 / -4.10 | 14 |
| fair_10 | 244 | 38.1% | 43.6% | -144.23 | -0.591 | +4.40 / -3.67 | 12 |
| fair_fav | 264 | 63.6% | 63.0% | +4.58 | +0.017 | +3.49 / -6.07 | 8 |
| late_favorite | 136 | 86.8% | 86.1% | +5.76 | +0.042 | +1.34 / -8.44 | 2 |
| maker_fav | 182 | 83.0% | 85.0% | -37.50 | -0.206 | +1.48 / -8.40 | 3 |
| momentum | 181 | 56.4% | 61.2% | -97.01 | -0.536 | +3.75 / -6.08 | 6 |
| pct_scalp | 253 | 27.3% | n/a | -83.52 | -0.330 | +1.35 / -0.96 | 21 |
| scalp | 221 | 31.7% | n/a | -60.53 | -0.274 | +0.71 / -0.73 | 12 |
| ALL | 2024 | 51.2% | n/a | -431.44 | -0.213 | +2.86 / -3.43 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
