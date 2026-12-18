# BTC 1h paper trading report

Updated: 2026-12-18 03:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 249 | 51.8% | 51.8% | -8.19 | -0.033 | +3.26 / -3.57 | 5 |
| fair_03 | 272 | 46.0% | 46.0% | -12.59 | -0.046 | +4.71 / -4.09 | 14 |
| fair_10 | 235 | 38.3% | 43.8% | -138.16 | -0.588 | +4.37 / -3.66 | 12 |
| fair_fav | 254 | 65.4% | 63.1% | +45.54 | +0.179 | +3.51 / -6.10 | 8 |
| late_favorite | 129 | 86.8% | 86.1% | +6.23 | +0.048 | +1.34 / -8.45 | 2 |
| maker_fav | 176 | 83.0% | 85.0% | -35.70 | -0.203 | +1.48 / -8.40 | 3 |
| momentum | 173 | 56.6% | 61.2% | -87.32 | -0.505 | +3.76 / -6.07 | 6 |
| pct_scalp | 243 | 25.9% | n/a | -87.38 | -0.360 | +1.36 / -0.96 | 21 |
| scalp | 213 | 31.5% | n/a | -58.42 | -0.274 | +0.72 / -0.73 | 12 |
| ALL | 1946 | 51.3% | n/a | -368.69 | -0.189 | +2.87 / -3.41 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
