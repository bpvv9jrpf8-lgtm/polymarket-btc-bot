# BTC 15m paper trading report

Updated: 2026-12-26 18:46 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 29 | 58.6% | 58.6% | -1.44 | -0.050 | +4.00 / -5.79 | 3 |
| control_random | 1510 | 49.1% | 49.1% | -49.88 | -0.033 | +3.40 / -3.35 | 12 |
| fade | 6 | 16.7% | 23.0% | -4.02 | -0.670 | +7.46 / -2.30 | 5 |
| fair_03 | 1663 | 49.3% | 49.2% | -61.94 | -0.037 | +4.20 / -4.16 | 12 |
| fair_10 | 1448 | 48.7% | 44.7% | +513.16 | +0.354 | +4.65 / -3.72 | 13 |
| fair_fav | 1520 | 67.8% | 64.9% | +374.30 | +0.246 | +3.28 / -6.16 | 4 |
| late_favorite | 678 | 86.3% | 87.0% | -62.08 | -0.092 | +1.27 / -8.63 | 3 |
| maker_fav | 780 | 80.4% | 86.3% | -464.80 | -0.596 | +1.35 / -8.57 | 3 |
| momentum | 883 | 65.7% | 62.3% | +260.28 | +0.295 | +3.68 / -6.19 | 4 |
| pct_scalp | 1403 | 38.1% | n/a | -290.69 | -0.207 | +1.55 / -1.29 | 11 |
| scalp | 596 | 43.8% | n/a | -90.04 | -0.151 | +1.04 / -1.08 | 15 |
| ALL | 10516 | 56.1% | n/a | +122.84 | +0.012 | +2.97 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
