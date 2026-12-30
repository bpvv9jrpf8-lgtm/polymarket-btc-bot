# BTC 5m paper trading report

Updated: 2026-12-30 03:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4975 | 47.6% | 48.8% | -786.56 | -0.158 | +2.93 / -2.96 | 15 |
| fade | 225 | 24.9% | 20.7% | +87.31 | +0.388 | +7.82 / -2.08 | 17 |
| fair_03 | 5618 | 40.4% | 39.6% | +209.94 | +0.037 | +4.72 / -3.14 | 14 |
| fair_10 | 4971 | 38.8% | 35.9% | +1215.66 | +0.245 | +5.25 / -2.93 | 15 |
| fair_fav | 3752 | 69.5% | 66.9% | +802.55 | +0.214 | +3.04 / -6.23 | 6 |
| late_favorite | 1243 | 88.6% | 87.6% | +98.97 | +0.080 | +1.21 / -8.72 | 3 |
| maker_fav | 1084 | 71.8% | 87.3% | -1678.20 | -1.548 | +1.24 / -8.65 | 5 |
| momentum | 945 | 61.5% | 59.7% | +125.64 | +0.133 | +3.87 / -5.83 | 8 |
| pct_scalp | 3029 | 46.4% | n/a | -540.89 | -0.179 | +1.96 / -2.02 | 11 |
| scalp | 410 | 55.9% | n/a | +39.00 | +0.095 | +1.60 / -1.81 | 9 |
| ALL | 26303 | 50.7% | n/a | -436.21 | -0.017 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
