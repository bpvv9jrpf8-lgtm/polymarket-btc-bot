# BTC 5m paper trading report

Updated: 2026-12-04 07:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 6 | 33.3% | 51.7% | -11.30 | -1.883 | +3.85 / -4.75 | 2 |
| control_random | 183 | 47.5% | 52.0% | -86.97 | -0.475 | +2.71 / -3.36 | 6 |
| fade | 25 | 12.0% | 20.6% | -22.34 | -0.894 | +8.10 / -2.12 | 8 |
| fair_03 | 502 | 39.0% | 37.8% | +40.54 | +0.081 | +4.97 / -3.05 | 12 |
| fair_10 | 454 | 32.4% | 33.3% | -58.32 | -0.128 | +5.51 / -2.83 | 15 |
| fair_fav | 205 | 66.8% | 66.9% | -10.87 | -0.053 | +3.00 / -6.21 | 5 |
| late_favorite | 109 | 89.0% | 87.3% | +15.91 | +0.146 | +1.26 / -8.85 | 2 |
| maker_fav | 37 | 67.6% | 88.0% | -75.70 | -2.046 | +1.21 / -8.83 | 2 |
| momentum | 95 | 58.9% | 58.2% | +2.37 | +0.025 | +3.94 / -5.59 | 4 |
| pct_scalp | 121 | 49.6% | n/a | -9.54 | -0.079 | +1.89 / -2.02 | 7 |
| scalp | 35 | 40.0% | n/a | -16.68 | -0.477 | +1.62 / -1.88 | 5 |
| ALL | 1772 | 46.5% | n/a | -232.89 | -0.131 | +3.61 / -3.38 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
