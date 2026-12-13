# BTC 5m paper trading report

Updated: 2026-12-13 18:20 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 23 | 56.5% | 51.7% | +9.96 | +0.433 | +4.47 / -4.82 | 2 |
| control_random | 1985 | 46.2% | 48.4% | -480.69 | -0.242 | +2.86 / -2.91 | 15 |
| fade | 79 | 24.1% | 21.2% | +19.57 | +0.248 | +7.78 / -2.14 | 10 |
| fair_03 | 2451 | 39.0% | 38.9% | -81.70 | -0.033 | +4.82 / -3.13 | 12 |
| fair_10 | 2156 | 37.2% | 35.2% | +346.14 | +0.161 | +5.36 / -2.91 | 15 |
| fair_fav | 1541 | 69.0% | 67.0% | +239.36 | +0.155 | +3.03 / -6.24 | 6 |
| late_favorite | 537 | 90.7% | 87.6% | +153.71 | +0.286 | +1.22 / -8.78 | 3 |
| maker_fav | 447 | 72.7% | 87.3% | -653.30 | -1.462 | +1.24 / -8.66 | 5 |
| momentum | 496 | 61.9% | 59.1% | +112.21 | +0.226 | +3.92 / -5.77 | 6 |
| pct_scalp | 1274 | 47.2% | n/a | -200.23 | -0.157 | +1.97 / -2.05 | 11 |
| scalp | 207 | 55.1% | n/a | +21.00 | +0.101 | +1.60 / -1.73 | 9 |
| ALL | 11196 | 50.0% | n/a | -513.97 | -0.046 | +3.30 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
