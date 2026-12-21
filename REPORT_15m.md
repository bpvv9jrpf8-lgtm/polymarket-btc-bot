# BTC 15m paper trading report

Updated: 2026-12-21 06:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 20 | 55.0% | 58.8% | -8.49 | -0.425 | +3.94 / -5.76 | 3 |
| control_random | 1171 | 48.8% | 49.5% | -115.02 | -0.098 | +3.34 / -3.38 | 12 |
| fade | 3 | 0.0% | 22.7% | -6.91 | -2.303 | +0.00 / -2.30 | 3 |
| fair_03 | 1291 | 50.1% | 49.3% | +44.30 | +0.034 | +4.18 / -4.13 | 12 |
| fair_10 | 1120 | 48.8% | 45.2% | +355.36 | +0.317 | +4.58 / -3.76 | 13 |
| fair_fav | 1181 | 67.7% | 65.0% | +265.04 | +0.224 | +3.27 / -6.17 | 4 |
| late_favorite | 527 | 86.0% | 87.0% | -67.14 | -0.127 | +1.26 / -8.63 | 3 |
| maker_fav | 605 | 80.0% | 86.3% | -384.00 | -0.635 | +1.35 / -8.56 | 3 |
| momentum | 694 | 65.9% | 62.4% | +208.88 | +0.301 | +3.67 / -6.19 | 4 |
| pct_scalp | 1087 | 38.4% | n/a | -214.26 | -0.197 | +1.54 / -1.28 | 11 |
| scalp | 476 | 41.6% | n/a | -113.62 | -0.239 | +0.97 / -1.10 | 15 |
| ALL | 8175 | 56.1% | n/a | -35.88 | -0.004 | +2.95 / -3.78 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
