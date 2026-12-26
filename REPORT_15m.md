# BTC 15m paper trading report

Updated: 2026-12-26 01:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 28 | 60.7% | 58.4% | +5.01 | +0.179 | +4.00 / -5.73 | 3 |
| control_random | 1470 | 49.2% | 49.0% | -25.15 | -0.017 | +3.40 / -3.32 | 12 |
| fade | 5 | 0.0% | 22.6% | -11.48 | -2.296 | +0.00 / -2.30 | 5 |
| fair_03 | 1619 | 49.3% | 49.3% | -76.15 | -0.047 | +4.18 / -4.16 | 12 |
| fair_10 | 1407 | 48.7% | 44.8% | +486.98 | +0.346 | +4.63 / -3.72 | 13 |
| fair_fav | 1480 | 68.0% | 65.0% | +378.06 | +0.255 | +3.28 / -6.17 | 4 |
| late_favorite | 664 | 86.1% | 87.0% | -71.04 | -0.107 | +1.26 / -8.63 | 3 |
| maker_fav | 758 | 80.5% | 86.3% | -444.40 | -0.586 | +1.35 / -8.57 | 3 |
| momentum | 869 | 65.9% | 62.2% | +279.84 | +0.322 | +3.68 / -6.19 | 4 |
| pct_scalp | 1364 | 38.3% | n/a | -272.77 | -0.200 | +1.55 / -1.28 | 11 |
| scalp | 584 | 43.2% | n/a | -101.93 | -0.175 | +1.02 / -1.08 | 15 |
| ALL | 10248 | 56.2% | n/a | +146.97 | +0.014 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
