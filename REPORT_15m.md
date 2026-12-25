# BTC 15m paper trading report

Updated: 2026-12-25 14:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 26 | 61.5% | 58.8% | +5.91 | +0.227 | +4.01 / -5.82 | 3 |
| control_random | 1449 | 49.5% | 49.1% | -2.72 | -0.002 | +3.39 / -3.33 | 12 |
| fade | 5 | 0.0% | 22.6% | -11.48 | -2.296 | +0.00 / -2.30 | 5 |
| fair_03 | 1597 | 49.2% | 49.3% | -92.48 | -0.058 | +4.18 / -4.16 | 12 |
| fair_10 | 1388 | 48.4% | 44.7% | +449.95 | +0.324 | +4.63 / -3.72 | 13 |
| fair_fav | 1460 | 67.9% | 65.0% | +365.68 | +0.250 | +3.28 / -6.17 | 4 |
| late_favorite | 659 | 86.2% | 87.0% | -67.82 | -0.103 | +1.26 / -8.63 | 3 |
| maker_fav | 749 | 80.6% | 86.4% | -428.00 | -0.571 | +1.35 / -8.58 | 3 |
| momentum | 859 | 65.9% | 62.2% | +273.01 | +0.318 | +3.68 / -6.19 | 4 |
| pct_scalp | 1347 | 38.5% | n/a | -264.35 | -0.196 | +1.55 / -1.29 | 11 |
| scalp | 577 | 43.0% | n/a | -101.65 | -0.176 | +1.02 / -1.08 | 15 |
| ALL | 10116 | 56.2% | n/a | +126.04 | +0.012 | +2.96 / -3.77 | 15 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
