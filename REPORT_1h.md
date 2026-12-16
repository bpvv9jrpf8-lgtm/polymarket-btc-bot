# BTC 1h paper trading report

Updated: 2026-12-16 23:01 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 230 | 50.9% | 51.9% | -32.60 | -0.142 | +3.23 / -3.63 | 5 |
| fair_03 | 250 | 46.4% | 46.4% | -11.60 | -0.046 | +4.68 / -4.13 | 14 |
| fair_10 | 219 | 38.8% | 44.2% | -127.75 | -0.583 | +4.32 / -3.69 | 12 |
| fair_fav | 236 | 65.3% | 63.3% | +35.99 | +0.152 | +3.50 / -6.13 | 8 |
| late_favorite | 120 | 87.5% | 86.1% | +13.65 | +0.114 | +1.33 / -8.42 | 2 |
| maker_fav | 162 | 82.7% | 85.0% | -36.50 | -0.225 | +1.48 / -8.41 | 3 |
| momentum | 163 | 56.4% | 61.2% | -85.84 | -0.527 | +3.75 / -6.06 | 6 |
| pct_scalp | 226 | 25.2% | n/a | -84.06 | -0.372 | +1.37 / -0.96 | 21 |
| scalp | 198 | 32.8% | n/a | -50.25 | -0.254 | +0.73 / -0.73 | 12 |
| ALL | 1805 | 51.3% | n/a | -375.21 | -0.208 | +2.85 / -3.43 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
