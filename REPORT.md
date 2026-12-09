# BTC 5m paper trading report

Updated: 2026-12-09 17:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 14 | 64.3% | 51.4% | +17.40 | +1.243 | +4.45 / -4.53 | 2 |
| control_random | 1210 | 48.0% | 49.4% | -203.46 | -0.168 | +2.83 / -2.93 | 12 |
| fade | 41 | 19.5% | 21.3% | -8.62 | -0.210 | +7.74 / -2.14 | 8 |
| fair_03 | 1619 | 38.7% | 37.8% | +80.21 | +0.050 | +4.93 / -3.04 | 12 |
| fair_10 | 1429 | 36.6% | 33.9% | +323.22 | +0.226 | +5.47 / -2.80 | 15 |
| fair_fav | 959 | 69.6% | 66.9% | +215.05 | +0.224 | +3.04 / -6.22 | 6 |
| late_favorite | 360 | 90.8% | 87.4% | +115.74 | +0.322 | +1.24 / -8.77 | 3 |
| maker_fav | 270 | 70.7% | 87.2% | -444.50 | -1.646 | +1.25 / -8.65 | 4 |
| momentum | 390 | 60.8% | 59.0% | +51.77 | +0.133 | +3.97 / -5.81 | 6 |
| pct_scalp | 787 | 46.3% | n/a | -140.57 | -0.179 | +1.98 / -2.04 | 11 |
| scalp | 153 | 51.0% | n/a | -6.45 | -0.042 | +1.60 / -1.75 | 9 |
| ALL | 7232 | 49.9% | n/a | -0.20 | -0.000 | +3.37 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
