# BTC 5m paper trading report

Updated: 2026-12-14 17:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 23 | 56.5% | 51.7% | +9.96 | +0.433 | +4.47 / -4.82 | 2 |
| control_random | 2182 | 46.7% | 48.6% | -482.03 | -0.221 | +2.85 / -2.92 | 15 |
| fade | 87 | 24.1% | 21.3% | +21.38 | +0.246 | +7.75 / -2.14 | 10 |
| fair_03 | 2651 | 38.5% | 38.6% | -137.96 | -0.052 | +4.83 / -3.11 | 12 |
| fair_10 | 2333 | 36.8% | 35.0% | +328.82 | +0.141 | +5.37 / -2.90 | 15 |
| fair_fav | 1662 | 68.7% | 67.0% | +199.05 | +0.120 | +3.02 / -6.24 | 6 |
| late_favorite | 578 | 89.8% | 87.6% | +112.71 | +0.195 | +1.21 / -8.76 | 3 |
| maker_fav | 485 | 72.4% | 87.3% | -722.60 | -1.490 | +1.24 / -8.65 | 5 |
| momentum | 516 | 61.4% | 59.1% | +94.65 | +0.183 | +3.91 / -5.75 | 6 |
| pct_scalp | 1382 | 46.8% | n/a | -245.73 | -0.178 | +1.95 / -2.06 | 11 |
| scalp | 219 | 55.3% | n/a | +17.95 | +0.082 | +1.59 / -1.78 | 9 |
| ALL | 12118 | 49.8% | n/a | -803.80 | -0.066 | +3.30 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
