# BTC 1h paper trading report

Updated: 2026-12-20 01:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 284 | 52.5% | 51.5% | +18.17 | +0.064 | +3.35 / -3.56 | 5 |
| fair_03 | 309 | 45.3% | 46.1% | -38.41 | -0.124 | +4.73 / -4.14 | 14 |
| fair_10 | 270 | 39.6% | 44.6% | -145.45 | -0.539 | +4.32 / -3.73 | 12 |
| fair_fav | 291 | 62.5% | 63.1% | -28.35 | -0.097 | +3.47 / -6.05 | 8 |
| late_favorite | 150 | 86.7% | 86.0% | +5.70 | +0.038 | +1.34 / -8.43 | 2 |
| maker_fav | 205 | 83.4% | 85.0% | -33.40 | -0.163 | +1.48 / -8.40 | 3 |
| momentum | 198 | 56.1% | 61.2% | -112.15 | -0.566 | +3.76 / -6.09 | 6 |
| pct_scalp | 278 | 28.4% | n/a | -86.09 | -0.310 | +1.35 / -0.97 | 21 |
| scalp | 242 | 31.0% | n/a | -70.78 | -0.292 | +0.73 / -0.75 | 12 |
| ALL | 2229 | 51.4% | n/a | -483.46 | -0.217 | +2.85 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
