# BTC 1h paper trading report

Updated: 2026-12-31 08:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 77.8% | 58.2% | +17.15 | +1.906 | +3.91 / -5.10 | 1 |
| control_random | 490 | 50.8% | 50.5% | +0.23 | +0.000 | +3.27 / -3.38 | 9 |
| fair_03 | 527 | 45.4% | 45.8% | -48.06 | -0.091 | +4.69 / -4.06 | 15 |
| fair_10 | 459 | 45.3% | 44.6% | +15.77 | +0.034 | +4.35 / -3.54 | 12 |
| fair_fav | 495 | 62.4% | 63.0% | -51.50 | -0.104 | +3.47 / -6.04 | 8 |
| late_favorite | 267 | 87.3% | 86.0% | +26.51 | +0.099 | +1.34 / -8.38 | 2 |
| maker_fav | 351 | 83.5% | 85.0% | -52.70 | -0.150 | +1.49 / -8.43 | 3 |
| momentum | 336 | 60.1% | 61.9% | -74.77 | -0.223 | +3.71 / -6.15 | 7 |
| pct_scalp | 472 | 28.6% | n/a | -147.83 | -0.313 | +1.35 / -0.98 | 25 |
| scalp | 418 | 33.0% | n/a | -105.83 | -0.253 | +0.73 / -0.74 | 12 |
| ALL | 3824 | 52.6% | n/a | -421.03 | -0.110 | +2.84 / -3.39 | 10 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
