# BTC 1h paper trading report

Updated: 2026-12-16 11:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 220 | 50.0% | 51.5% | -40.64 | -0.185 | +3.26 / -3.63 | 5 |
| fair_03 | 240 | 45.4% | 46.3% | -32.82 | -0.137 | +4.68 / -4.15 | 14 |
| fair_10 | 211 | 38.4% | 44.3% | -133.69 | -0.634 | +4.32 / -3.72 | 12 |
| fair_fav | 226 | 64.6% | 63.3% | +18.35 | +0.081 | +3.48 / -6.13 | 8 |
| late_favorite | 118 | 88.1% | 86.2% | +20.02 | +0.170 | +1.33 / -8.43 | 2 |
| maker_fav | 154 | 83.1% | 85.0% | -29.00 | -0.188 | +1.48 / -8.42 | 3 |
| momentum | 157 | 56.7% | 61.3% | -79.64 | -0.507 | +3.74 / -6.07 | 6 |
| pct_scalp | 216 | 24.5% | n/a | -84.52 | -0.391 | +1.37 / -0.96 | 21 |
| scalp | 190 | 31.6% | n/a | -51.61 | -0.272 | +0.73 / -0.73 | 12 |
| ALL | 1733 | 50.8% | n/a | -409.79 | -0.236 | +2.85 / -3.43 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
