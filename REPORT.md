# BTC 5m paper trading report

Updated: 2026-12-21 00:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 37 | 51.4% | 53.2% | -8.54 | -0.231 | +4.32 / -5.03 | 2 |
| control_random | 3269 | 48.0% | 49.0% | -439.91 | -0.135 | +2.92 / -2.95 | 15 |
| fade | 148 | 27.7% | 20.7% | +99.00 | +0.669 | +7.82 / -2.07 | 10 |
| fair_03 | 3807 | 39.9% | 39.1% | +160.41 | +0.042 | +4.80 / -3.12 | 14 |
| fair_10 | 3362 | 37.7% | 35.2% | +710.57 | +0.211 | +5.36 / -2.91 | 15 |
| fair_fav | 2477 | 69.0% | 67.1% | +373.50 | +0.151 | +3.02 / -6.22 | 6 |
| late_favorite | 841 | 88.6% | 87.6% | +64.32 | +0.076 | +1.21 / -8.71 | 3 |
| maker_fav | 734 | 71.4% | 87.3% | -1166.20 | -1.589 | +1.24 / -8.65 | 5 |
| momentum | 723 | 60.4% | 59.7% | +21.02 | +0.029 | +3.87 / -5.85 | 8 |
| pct_scalp | 2042 | 45.7% | n/a | -446.96 | -0.219 | +1.97 / -2.06 | 11 |
| scalp | 299 | 53.5% | n/a | -0.08 | -0.000 | +1.61 / -1.85 | 9 |
| ALL | 17739 | 50.3% | n/a | -632.87 | -0.036 | +3.31 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
