# BTC 15m paper trading report

Updated: 2026-12-25 08:16 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 61.5% | 58.8% | +5.91 | +0.227 | +4.01 / -5.82 | 3 |
| control_random | 1430 | 49.4% | 49.1% | -7.00 | -0.005 | +3.40 / -3.33 | 12 |
| fade | 5 | 0.0% | 22.6% | -11.48 | -2.296 | +0.00 / -2.30 | 5 |
| fair_03 | 1575 | 49.5% | 49.4% | -42.68 | -0.027 | +4.19 / -4.16 | 12 |
| fair_10 | 1367 | 48.5% | 44.9% | +433.60 | +0.317 | +4.62 / -3.74 | 13 |
| fair_fav | 1441 | 67.9% | 64.9% | +356.29 | +0.247 | +3.28 / -6.16 | 4 |
| late_favorite | 649 | 86.1% | 87.0% | -70.49 | -0.109 | +1.26 / -8.64 | 3 |
| maker_fav | 738 | 80.8% | 86.4% | -414.00 | -0.561 | +1.35 / -8.57 | 3 |
| momentum | 846 | 66.1% | 62.2% | +285.04 | +0.337 | +3.68 / -6.18 | 4 |
| pct_scalp | 1329 | 38.4% | n/a | -262.17 | -0.197 | +1.55 / -1.29 | 11 |
| scalp | 566 | 42.6% | n/a | -105.92 | -0.187 | +1.02 / -1.08 | 15 |
| ALL | 9972 | 56.2% | n/a | +167.10 | +0.017 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
