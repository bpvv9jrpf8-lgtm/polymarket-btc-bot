# BTC 1h paper trading report

Updated: 2026-12-17 16:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 2 | 100.0% | 63.0% | +7.30 | +3.651 | +3.65 / +0.00 | 0 |
| control_random | 242 | 51.2% | 51.7% | -19.18 | -0.079 | +3.26 / -3.59 | 5 |
| fair_03 | 263 | 46.0% | 46.4% | -21.31 | -0.081 | +4.68 / -4.14 | 14 |
| fair_10 | 230 | 38.7% | 44.3% | -138.82 | -0.604 | +4.32 / -3.71 | 12 |
| fair_fav | 248 | 64.9% | 63.2% | +31.92 | +0.129 | +3.50 / -6.11 | 8 |
| late_favorite | 126 | 87.3% | 86.0% | +13.09 | +0.104 | +1.34 / -8.41 | 2 |
| maker_fav | 173 | 83.2% | 85.0% | -30.00 | -0.173 | +1.48 / -8.41 | 3 |
| momentum | 170 | 56.5% | 61.2% | -88.98 | -0.523 | +3.75 / -6.07 | 6 |
| pct_scalp | 238 | 26.5% | n/a | -81.48 | -0.342 | +1.36 / -0.96 | 21 |
| scalp | 209 | 31.6% | n/a | -57.04 | -0.273 | +0.72 / -0.73 | 12 |
| ALL | 1901 | 51.3% | n/a | -384.50 | -0.202 | +2.85 / -3.42 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
