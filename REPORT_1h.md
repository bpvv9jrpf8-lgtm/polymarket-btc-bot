# BTC 1h paper trading report

Updated: 2026-12-17 04:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 1 | 100.0% | 62.0% | +3.75 | +3.751 | +3.75 / +0.00 | 0 |
| control_random | 233 | 50.6% | 51.7% | -34.18 | -0.147 | +3.21 / -3.59 | 5 |
| fair_03 | 254 | 46.5% | 46.3% | -6.87 | -0.027 | +4.68 / -4.11 | 14 |
| fair_10 | 221 | 38.9% | 44.2% | -125.55 | -0.568 | +4.32 / -3.68 | 12 |
| fair_fav | 240 | 65.4% | 63.3% | +39.21 | +0.163 | +3.48 / -6.12 | 8 |
| late_favorite | 120 | 87.5% | 86.1% | +13.65 | +0.114 | +1.33 / -8.42 | 2 |
| maker_fav | 166 | 83.1% | 85.0% | -30.90 | -0.186 | +1.48 / -8.41 | 3 |
| momentum | 164 | 56.7% | 61.2% | -81.09 | -0.494 | +3.76 / -6.06 | 6 |
| pct_scalp | 229 | 25.8% | n/a | -82.64 | -0.361 | +1.36 / -0.96 | 21 |
| scalp | 201 | 32.8% | n/a | -51.34 | -0.255 | +0.72 / -0.73 | 12 |
| ALL | 1829 | 51.4% | n/a | -355.94 | -0.195 | +2.84 / -3.41 | 9 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.
