# BTC 1h paper trading report

Updated: 2026-12-30 15:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 77.8% | 58.2% | +17.15 | +1.906 | +3.91 / -5.10 | 1 |
| control_random | 479 | 51.4% | 50.5% | +23.33 | +0.049 | +3.28 / -3.37 | 9 |
| fair_03 | 513 | 45.2% | 46.0% | -61.06 | -0.119 | +4.67 / -4.07 | 15 |
| fair_10 | 446 | 46.0% | 45.1% | +22.19 | +0.050 | +4.31 / -3.57 | 12 |
| fair_fav | 482 | 63.1% | 63.0% | -19.80 | -0.041 | +3.47 / -6.05 | 8 |
| late_favorite | 259 | 87.3% | 86.0% | +27.28 | +0.105 | +1.34 / -8.37 | 2 |
| maker_fav | 343 | 83.7% | 85.0% | -44.10 | -0.129 | +1.49 / -8.42 | 3 |
| momentum | 328 | 60.1% | 61.9% | -75.28 | -0.230 | +3.71 / -6.16 | 7 |
| pct_scalp | 460 | 28.9% | n/a | -141.17 | -0.307 | +1.35 / -0.98 | 25 |
| scalp | 407 | 32.9% | n/a | -102.67 | -0.252 | +0.73 / -0.73 | 12 |
| ALL | 3726 | 52.9% | n/a | -354.12 | -0.095 | +2.84 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
