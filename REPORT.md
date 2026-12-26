# BTC 5m paper trading report

Updated: 2026-12-26 13:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 47 | 51.1% | 52.5% | -9.03 | -0.192 | +4.46 / -5.05 | 3 |
| control_random | 4323 | 47.9% | 49.0% | -645.60 | -0.149 | +2.89 / -2.94 | 15 |
| fade | 193 | 25.9% | 20.6% | +95.00 | +0.492 | +7.83 / -2.07 | 17 |
| fair_03 | 4926 | 40.3% | 39.4% | +276.73 | +0.056 | +4.74 / -3.11 | 14 |
| fair_10 | 4354 | 38.6% | 35.6% | +1150.82 | +0.264 | +5.29 / -2.90 | 15 |
| fair_fav | 3264 | 69.7% | 67.1% | +718.35 | +0.220 | +3.02 / -6.23 | 6 |
| late_favorite | 1101 | 89.2% | 87.5% | +156.73 | +0.142 | +1.21 / -8.70 | 3 |
| maker_fav | 945 | 71.7% | 87.3% | -1466.80 | -1.552 | +1.24 / -8.65 | 5 |
| momentum | 883 | 61.4% | 59.8% | +100.89 | +0.114 | +3.86 / -5.84 | 8 |
| pct_scalp | 2642 | 46.7% | n/a | -452.10 | -0.171 | +1.95 / -2.03 | 11 |
| scalp | 364 | 54.4% | n/a | +16.78 | +0.046 | +1.61 / -1.82 | 9 |
| ALL | 23042 | 50.9% | n/a | -58.24 | -0.003 | +3.29 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
