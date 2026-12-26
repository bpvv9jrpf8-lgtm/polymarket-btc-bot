# BTC 15m paper trading report

Updated: 2026-12-26 13:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 28 | 60.7% | 58.4% | +5.01 | +0.179 | +4.00 / -5.73 | 3 |
| control_random | 1491 | 49.0% | 48.9% | -47.43 | -0.032 | +3.40 / -3.33 | 12 |
| fade | 6 | 16.7% | 23.0% | -4.02 | -0.670 | +7.46 / -2.30 | 5 |
| fair_03 | 1641 | 49.2% | 49.2% | -74.35 | -0.045 | +4.19 / -4.15 | 12 |
| fair_10 | 1427 | 48.6% | 44.8% | +480.08 | +0.336 | +4.64 / -3.72 | 13 |
| fair_fav | 1500 | 68.1% | 64.9% | +402.41 | +0.268 | +3.28 / -6.16 | 4 |
| late_favorite | 670 | 86.3% | 87.0% | -62.49 | -0.093 | +1.27 / -8.63 | 3 |
| maker_fav | 769 | 80.5% | 86.3% | -448.20 | -0.583 | +1.35 / -8.57 | 3 |
| momentum | 877 | 65.8% | 62.2% | +269.16 | +0.307 | +3.68 / -6.19 | 4 |
| pct_scalp | 1384 | 38.2% | n/a | -282.37 | -0.204 | +1.55 / -1.29 | 11 |
| scalp | 591 | 43.7% | n/a | -95.06 | -0.161 | +1.02 / -1.08 | 15 |
| ALL | 10384 | 56.1% | n/a | +142.74 | +0.014 | +2.96 / -3.76 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
