# BTC 5m paper trading report

Updated: 2026-12-05 05:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 9 | 44.4% | 49.9% | -5.34 | -0.594 | +4.33 / -4.53 | 2 |
| control_random | 378 | 50.5% | 50.9% | -24.91 | -0.066 | +2.81 / -3.00 | 7 |
| fade | 28 | 17.9% | 20.7% | -8.85 | -0.316 | +7.87 / -2.09 | 8 |
| fair_03 | 711 | 38.8% | 37.9% | +34.29 | +0.048 | +4.87 / -3.01 | 12 |
| fair_10 | 637 | 33.0% | 33.5% | -59.76 | -0.094 | +5.39 / -2.79 | 15 |
| fair_fav | 344 | 69.2% | 66.9% | +64.53 | +0.188 | +3.03 / -6.20 | 5 |
| late_favorite | 153 | 89.5% | 87.2% | +32.19 | +0.210 | +1.26 / -8.75 | 2 |
| maker_fav | 81 | 72.8% | 87.8% | -121.10 | -1.495 | +1.22 / -8.76 | 3 |
| momentum | 161 | 60.9% | 58.0% | +38.50 | +0.239 | +4.00 / -5.62 | 6 |
| pct_scalp | 242 | 47.5% | n/a | -30.56 | -0.126 | +2.00 / -2.05 | 7 |
| scalp | 55 | 47.3% | n/a | -10.50 | -0.191 | +1.53 / -1.73 | 5 |
| ALL | 2799 | 48.6% | n/a | -91.51 | -0.033 | +3.46 / -3.33 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
