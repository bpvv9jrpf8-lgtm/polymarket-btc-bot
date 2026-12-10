# BTC 15m paper trading report

Updated: 2026-12-10 10:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 7 | 71.4% | 61.0% | +6.96 | +0.994 | +3.81 / -6.05 | 1 |
| control_random | 458 | 50.4% | 51.5% | -66.08 | -0.144 | +3.20 / -3.55 | 12 |
| fair_03 | 510 | 49.8% | 48.9% | +24.25 | +0.048 | +4.26 / -4.13 | 11 |
| fair_10 | 445 | 46.7% | 44.6% | +76.46 | +0.172 | +4.61 / -3.72 | 12 |
| fair_fav | 460 | 66.7% | 65.5% | +36.02 | +0.078 | +3.23 / -6.26 | 4 |
| late_favorite | 193 | 89.1% | 87.2% | +32.47 | +0.168 | +1.23 / -8.55 | 1 |
| maker_fav | 218 | 78.0% | 86.2% | -178.60 | -0.819 | +1.35 / -8.50 | 2 |
| momentum | 308 | 63.6% | 62.0% | +36.41 | +0.118 | +3.68 / -6.12 | 4 |
| pct_scalp | 430 | 40.0% | n/a | -78.60 | -0.183 | +1.58 / -1.36 | 11 |
| scalp | 193 | 36.3% | n/a | -71.40 | -0.370 | +0.93 / -1.11 | 15 |
| ALL | 3222 | 55.4% | n/a | -182.10 | -0.057 | +2.97 / -3.81 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
