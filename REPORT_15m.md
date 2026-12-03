# BTC 15m paper trading report

Updated: 2026-12-03 13:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 63.0% | +3.65 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 14 | 42.9% | 50.8% | -11.52 | -0.823 | +2.79 / -3.53 | 4 |
| fair_03 | 21 | 42.9% | 43.1% | -1.48 | -0.071 | +4.96 / -3.84 | 3 |
| fair_10 | 18 | 44.4% | 42.6% | +2.58 | +0.143 | +4.31 / -3.19 | 3 |
| fair_fav | 16 | 68.8% | 64.9% | +5.39 | +0.337 | +3.19 / -5.95 | 2 |
| late_favorite | 8 | 87.5% | 87.5% | -0.18 | -0.023 | +1.25 / -8.92 | 1 |
| maker_fav | 7 | 85.7% | 85.0% | +0.50 | +0.071 | +1.50 / -8.50 | 1 |
| momentum | 11 | 72.7% | 61.1% | +12.27 | +1.115 | +3.95 / -6.45 | 1 |
| pct_scalp | 16 | 43.8% | n/a | -5.16 | -0.322 | +1.78 / -1.96 | 5 |
| scalp | 5 | 60.0% | n/a | +1.03 | +0.206 | +0.88 / -0.80 | 2 |
| ALL | 117 | 56.4% | n/a | +7.08 | +0.060 | +3.02 / -3.76 | 12 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
