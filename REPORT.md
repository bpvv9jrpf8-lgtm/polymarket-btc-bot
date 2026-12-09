# BTC 5m paper trading report

Updated: 2026-12-09 12:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 13 | 61.5% | 50.8% | +13.26 | +1.020 | +4.49 / -4.53 | 2 |
| control_random | 1159 | 47.8% | 49.3% | -208.17 | -0.180 | +2.83 / -2.94 | 12 |
| fade | 41 | 19.5% | 21.3% | -8.62 | -0.210 | +7.74 / -2.14 | 8 |
| fair_03 | 1565 | 38.7% | 37.9% | +73.67 | +0.047 | +4.93 / -3.04 | 12 |
| fair_10 | 1384 | 36.3% | 33.8% | +292.42 | +0.211 | +5.49 / -2.80 | 15 |
| fair_fav | 926 | 69.4% | 66.8% | +202.91 | +0.219 | +3.05 / -6.20 | 6 |
| late_favorite | 346 | 91.3% | 87.4% | +129.35 | +0.374 | +1.24 / -8.76 | 2 |
| maker_fav | 256 | 69.9% | 87.1% | -440.60 | -1.721 | +1.26 / -8.64 | 4 |
| momentum | 379 | 60.2% | 58.9% | +29.61 | +0.078 | +3.97 / -5.80 | 6 |
| pct_scalp | 762 | 46.2% | n/a | -146.98 | -0.193 | +1.97 / -2.05 | 11 |
| scalp | 150 | 50.7% | n/a | -8.16 | -0.054 | +1.61 / -1.76 | 9 |
| ALL | 6981 | 49.7% | n/a | -71.31 | -0.010 | +3.37 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
