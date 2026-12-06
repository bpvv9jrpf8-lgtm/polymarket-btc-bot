# BTC 5m paper trading report

Updated: 2026-12-06 21:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 706 | 48.7% | 49.3% | -60.43 | -0.086 | +2.85 / -2.88 | 12 |
| fade | 37 | 18.9% | 21.0% | -8.96 | -0.242 | +7.75 / -2.11 | 8 |
| fair_03 | 1074 | 37.8% | 37.8% | -43.75 | -0.041 | +4.90 / -3.04 | 12 |
| fair_10 | 960 | 33.5% | 33.3% | -16.12 | -0.017 | +5.50 / -2.80 | 15 |
| fair_fav | 587 | 69.2% | 66.9% | +110.49 | +0.188 | +3.07 / -6.26 | 6 |
| late_favorite | 234 | 90.2% | 87.3% | +62.75 | +0.268 | +1.25 / -8.74 | 2 |
| maker_fav | 148 | 70.9% | 87.2% | -241.30 | -1.630 | +1.25 / -8.67 | 4 |
| momentum | 270 | 61.5% | 58.2% | +75.09 | +0.278 | +4.06 / -5.75 | 6 |
| pct_scalp | 471 | 47.8% | n/a | -51.66 | -0.110 | +2.03 / -2.06 | 7 |
| scalp | 96 | 52.1% | n/a | -6.93 | -0.072 | +1.55 / -1.83 | 5 |
| ALL | 4593 | 48.9% | n/a | -182.40 | -0.040 | +3.41 / -3.34 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
