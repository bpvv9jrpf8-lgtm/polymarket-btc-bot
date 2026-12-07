# BTC 5m paper trading report

Updated: 2026-12-07 03:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 730 | 48.5% | 49.0% | -61.93 | -0.085 | +2.85 / -2.85 | 12 |
| fade | 37 | 18.9% | 21.0% | -8.96 | -0.242 | +7.75 / -2.11 | 8 |
| fair_03 | 1107 | 37.8% | 37.8% | -43.45 | -0.039 | +4.90 / -3.03 | 12 |
| fair_10 | 988 | 33.5% | 33.3% | -19.25 | -0.019 | +5.51 / -2.80 | 15 |
| fair_fav | 608 | 69.1% | 66.8% | +110.87 | +0.182 | +3.06 / -6.24 | 6 |
| late_favorite | 240 | 90.4% | 87.3% | +70.21 | +0.293 | +1.25 / -8.74 | 2 |
| maker_fav | 155 | 70.3% | 87.3% | -262.90 | -1.696 | +1.25 / -8.68 | 4 |
| momentum | 280 | 61.1% | 58.2% | +67.70 | +0.242 | +4.05 / -5.73 | 6 |
| pct_scalp | 491 | 47.5% | n/a | -67.71 | -0.138 | +2.01 / -2.08 | 7 |
| scalp | 101 | 50.5% | n/a | -16.25 | -0.161 | +1.56 / -1.92 | 5 |
| ALL | 4747 | 48.8% | n/a | -233.26 | -0.049 | +3.40 / -3.34 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
