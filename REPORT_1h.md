# BTC 1h paper trading report

Updated: 2026-12-14 17:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 197 | 50.3% | 52.2% | -46.27 | -0.235 | +3.23 / -3.74 | 5 |
| fair_03 | 216 | 45.8% | 46.9% | -32.06 | -0.148 | +4.65 / -4.21 | 14 |
| fair_10 | 190 | 37.9% | 45.1% | -144.65 | -0.761 | +4.26 / -3.83 | 12 |
| fair_fav | 205 | 64.4% | 63.3% | +12.00 | +0.059 | +3.49 / -6.15 | 8 |
| late_favorite | 108 | 88.0% | 86.1% | +17.64 | +0.163 | +1.34 / -8.45 | 2 |
| maker_fav | 136 | 82.4% | 85.0% | -35.80 | -0.263 | +1.48 / -8.42 | 3 |
| momentum | 141 | 56.7% | 61.2% | -69.27 | -0.491 | +3.76 / -6.07 | 6 |
| pct_scalp | 197 | 24.9% | n/a | -76.88 | -0.390 | +1.36 / -0.97 | 21 |
| scalp | 174 | 29.9% | n/a | -52.25 | -0.300 | +0.73 / -0.74 | 12 |
| ALL | 1565 | 50.5% | n/a | -423.79 | -0.271 | +2.85 / -3.46 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
