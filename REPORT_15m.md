# BTC 15m paper trading report

Updated: 2026-12-17 22:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 14 | 64.3% | 58.8% | +7.01 | +0.501 | +3.95 / -5.71 | 2 |
| control_random | 948 | 48.3% | 49.5% | -150.51 | -0.159 | +3.31 / -3.40 | 12 |
| fade | 2 | 0.0% | 21.0% | -4.27 | -2.135 | +0.00 / -2.13 | 2 |
| fair_03 | 1055 | 49.7% | 49.2% | -0.87 | -0.001 | +4.18 / -4.13 | 12 |
| fair_10 | 920 | 47.7% | 44.9% | +223.64 | +0.243 | +4.59 / -3.72 | 13 |
| fair_fav | 962 | 68.1% | 65.0% | +257.71 | +0.268 | +3.29 / -6.18 | 4 |
| late_favorite | 412 | 87.6% | 87.1% | +13.66 | +0.033 | +1.26 / -8.64 | 2 |
| maker_fav | 492 | 80.9% | 86.4% | -270.90 | -0.551 | +1.34 / -8.55 | 3 |
| momentum | 576 | 66.1% | 62.4% | +186.07 | +0.323 | +3.66 / -6.19 | 4 |
| pct_scalp | 890 | 39.9% | n/a | -139.42 | -0.157 | +1.56 / -1.29 | 11 |
| scalp | 395 | 41.8% | n/a | -103.85 | -0.263 | +0.95 / -1.14 | 15 |
| ALL | 6666 | 56.2% | n/a | +18.26 | +0.003 | +2.94 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
