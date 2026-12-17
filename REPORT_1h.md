# BTC 1h paper trading report

Updated: 2026-12-17 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 246 | 51.2% | 51.6% | -19.32 | -0.079 | +3.25 / -3.57 | 5 |
| fair_03 | 268 | 46.3% | 46.2% | -10.13 | -0.038 | +4.71 / -4.13 | 14 |
| fair_10 | 233 | 38.2% | 44.1% | -146.02 | -0.627 | +4.32 / -3.68 | 12 |
| fair_fav | 252 | 65.1% | 63.0% | +40.51 | +0.161 | +3.52 / -6.10 | 8 |
| late_favorite | 128 | 87.5% | 86.1% | +15.25 | +0.119 | +1.34 / -8.41 | 2 |
| maker_fav | 175 | 83.4% | 85.0% | -27.40 | -0.157 | +1.48 / -8.41 | 3 |
| momentum | 172 | 57.0% | 61.2% | -80.77 | -0.470 | +3.76 / -6.07 | 6 |
| pct_scalp | 242 | 26.0% | n/a | -85.98 | -0.355 | +1.36 / -0.96 | 21 |
| scalp | 211 | 31.8% | n/a | -57.23 | -0.271 | +0.72 / -0.73 | 12 |
| ALL | 1929 | 51.4% | n/a | -363.80 | -0.189 | +2.86 / -3.41 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
