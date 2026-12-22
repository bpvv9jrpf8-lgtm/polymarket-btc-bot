# BTC 5m paper trading report

Updated: 2026-12-22 22:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 43 | 51.2% | 52.2% | -6.53 | -0.152 | +4.41 / -4.93 | 3 |
| control_random | 3651 | 47.6% | 48.8% | -538.97 | -0.148 | +2.91 / -2.93 | 15 |
| fade | 170 | 25.3% | 20.7% | +73.06 | +0.430 | +7.82 / -2.07 | 17 |
| fair_03 | 4212 | 39.8% | 39.1% | +146.60 | +0.035 | +4.79 / -3.11 | 14 |
| fair_10 | 3726 | 38.2% | 35.3% | +929.89 | +0.250 | +5.34 / -2.90 | 15 |
| fair_fav | 2758 | 69.1% | 67.0% | +480.45 | +0.174 | +3.03 / -6.23 | 6 |
| late_favorite | 932 | 88.5% | 87.6% | +64.00 | +0.069 | +1.21 / -8.69 | 3 |
| maker_fav | 814 | 71.6% | 87.3% | -1274.40 | -1.566 | +1.24 / -8.65 | 5 |
| momentum | 795 | 60.5% | 59.7% | +23.56 | +0.030 | +3.87 / -5.86 | 8 |
| pct_scalp | 2272 | 46.2% | n/a | -449.45 | -0.198 | +1.96 / -2.05 | 11 |
| scalp | 329 | 54.7% | n/a | +14.46 | +0.044 | +1.62 / -1.86 | 9 |
| ALL | 19702 | 50.4% | n/a | -537.33 | -0.027 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
