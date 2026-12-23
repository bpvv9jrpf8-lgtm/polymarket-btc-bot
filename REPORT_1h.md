# BTC 1h paper trading report

Updated: 2026-12-23 04:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 100.0% | 59.0% | +16.20 | +4.051 | +4.05 / +0.00 | 0 |
| control_random | 340 | 52.9% | 51.5% | +35.51 | +0.104 | +3.32 / -3.51 | 6 |
| fair_03 | 371 | 44.5% | 45.5% | -55.23 | -0.149 | +4.75 / -4.07 | 14 |
| fair_10 | 318 | 41.5% | 44.4% | -104.54 | -0.329 | +4.40 / -3.68 | 12 |
| fair_fav | 348 | 61.5% | 63.2% | -74.53 | -0.214 | +3.45 / -6.07 | 8 |
| late_favorite | 173 | 87.3% | 86.2% | +14.77 | +0.085 | +1.32 / -8.40 | 2 |
| maker_fav | 242 | 83.9% | 85.1% | -28.90 | -0.119 | +1.48 / -8.43 | 3 |
| momentum | 233 | 55.4% | 61.4% | -152.63 | -0.655 | +3.75 / -6.12 | 7 |
| pct_scalp | 330 | 29.7% | n/a | -90.79 | -0.275 | +1.35 / -0.96 | 21 |
| scalp | 288 | 31.2% | n/a | -82.60 | -0.287 | +0.72 / -0.75 | 12 |
| ALL | 2647 | 51.6% | n/a | -522.73 | -0.197 | +2.85 / -3.45 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
