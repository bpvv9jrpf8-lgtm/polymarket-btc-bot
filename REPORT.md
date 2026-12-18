# BTC 5m paper trading report

Updated: 2026-12-18 09:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 30 | 53.3% | 52.0% | +2.50 | +0.083 | +4.41 / -4.86 | 2 |
| control_random | 2740 | 47.8% | 49.0% | -408.95 | -0.149 | +2.88 / -2.93 | 15 |
| fade | 112 | 25.9% | 20.8% | +52.99 | +0.473 | +7.84 / -2.10 | 10 |
| fair_03 | 3254 | 39.2% | 38.8% | +13.79 | +0.004 | +4.83 / -3.11 | 14 |
| fair_10 | 2862 | 37.1% | 35.0% | +489.41 | +0.171 | +5.39 / -2.91 | 15 |
| fair_fav | 2080 | 68.6% | 67.0% | +239.64 | +0.115 | +3.02 / -6.23 | 6 |
| late_favorite | 732 | 88.5% | 87.6% | +48.01 | +0.066 | +1.20 / -8.72 | 3 |
| maker_fav | 611 | 70.7% | 87.3% | -1012.20 | -1.657 | +1.24 / -8.66 | 5 |
| momentum | 645 | 60.5% | 59.6% | +22.54 | +0.035 | +3.88 / -5.85 | 8 |
| pct_scalp | 1719 | 46.5% | n/a | -332.25 | -0.193 | +1.96 / -2.07 | 11 |
| scalp | 262 | 54.2% | n/a | +7.95 | +0.030 | +1.59 / -1.81 | 9 |
| ALL | 15047 | 50.0% | n/a | -876.56 | -0.058 | +3.31 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
