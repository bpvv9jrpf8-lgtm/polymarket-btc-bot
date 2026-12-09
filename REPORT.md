# BTC 5m paper trading report

Updated: 2026-12-09 06:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 13 | 61.5% | 50.8% | +13.26 | +1.020 | +4.49 / -4.53 | 2 |
| control_random | 1112 | 47.8% | 49.2% | -183.28 | -0.165 | +2.85 / -2.93 | 12 |
| fade | 41 | 19.5% | 21.3% | -8.62 | -0.210 | +7.74 / -2.14 | 8 |
| fair_03 | 1518 | 38.9% | 37.9% | +89.19 | +0.059 | +4.93 / -3.04 | 12 |
| fair_10 | 1342 | 36.7% | 33.8% | +331.22 | +0.247 | +5.50 / -2.79 | 15 |
| fair_fav | 896 | 69.3% | 66.8% | +185.02 | +0.206 | +3.04 / -6.19 | 6 |
| late_favorite | 335 | 91.6% | 87.3% | +136.97 | +0.409 | +1.24 / -8.75 | 2 |
| maker_fav | 243 | 70.4% | 87.1% | -407.20 | -1.676 | +1.26 / -8.64 | 4 |
| momentum | 371 | 59.6% | 58.9% | +6.31 | +0.017 | +3.97 / -5.80 | 6 |
| pct_scalp | 742 | 46.4% | n/a | -137.87 | -0.186 | +1.98 / -2.06 | 11 |
| scalp | 147 | 50.3% | n/a | -12.49 | -0.085 | +1.58 / -1.77 | 9 |
| ALL | 6760 | 49.8% | n/a | +12.51 | +0.002 | +3.38 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
