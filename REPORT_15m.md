# BTC 15m paper trading report

Updated: 2026-12-23 04:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 25 | 60.0% | 58.7% | +2.06 | +0.082 | +4.02 / -5.82 | 3 |
| control_random | 1313 | 49.0% | 49.3% | -77.04 | -0.059 | +3.35 / -3.34 | 12 |
| fade | 4 | 0.0% | 22.2% | -9.04 | -2.261 | +0.00 / -2.26 | 4 |
| fair_03 | 1445 | 49.6% | 49.2% | -18.78 | -0.013 | +4.18 / -4.13 | 12 |
| fair_10 | 1249 | 48.1% | 44.8% | +363.93 | +0.291 | +4.63 / -3.73 | 13 |
| fair_fav | 1320 | 68.0% | 65.0% | +327.66 | +0.248 | +3.27 / -6.15 | 4 |
| late_favorite | 590 | 85.4% | 87.0% | -105.82 | -0.179 | +1.26 / -8.64 | 3 |
| maker_fav | 679 | 80.3% | 86.4% | -417.80 | -0.615 | +1.34 / -8.57 | 3 |
| momentum | 775 | 66.1% | 62.2% | +259.66 | +0.335 | +3.68 / -6.17 | 4 |
| pct_scalp | 1218 | 38.6% | n/a | -228.79 | -0.188 | +1.55 / -1.28 | 11 |
| scalp | 525 | 42.1% | n/a | -111.98 | -0.213 | +0.99 / -1.08 | 15 |
| ALL | 9143 | 56.1% | n/a | -15.94 | -0.002 | +2.95 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
