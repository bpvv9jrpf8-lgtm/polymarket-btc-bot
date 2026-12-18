# BTC 5m paper trading report

Updated: 2026-12-18 03:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 29 | 55.2% | 52.6% | +6.15 | +0.212 | +4.41 / -4.96 | 2 |
| control_random | 2692 | 47.6% | 48.9% | -432.66 | -0.161 | +2.88 / -2.93 | 15 |
| fade | 109 | 25.7% | 20.8% | +49.09 | +0.450 | +7.84 / -2.10 | 10 |
| fair_03 | 3197 | 39.2% | 38.8% | -14.42 | -0.005 | +4.83 / -3.12 | 12 |
| fair_10 | 2811 | 37.1% | 35.1% | +466.72 | +0.166 | +5.39 / -2.92 | 15 |
| fair_fav | 2044 | 68.4% | 66.9% | +218.28 | +0.107 | +3.02 / -6.22 | 6 |
| late_favorite | 720 | 88.3% | 87.6% | +33.87 | +0.047 | +1.20 / -8.72 | 3 |
| maker_fav | 600 | 71.0% | 87.3% | -977.00 | -1.628 | +1.24 / -8.66 | 5 |
| momentum | 636 | 60.2% | 59.6% | +8.98 | +0.014 | +3.88 / -5.84 | 8 |
| pct_scalp | 1692 | 46.5% | n/a | -332.78 | -0.197 | +1.96 / -2.07 | 11 |
| scalp | 261 | 54.4% | n/a | +8.85 | +0.034 | +1.59 / -1.82 | 9 |
| ALL | 14791 | 50.0% | n/a | -964.92 | -0.065 | +3.30 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
