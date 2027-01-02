# BTC 5m paper trading report

Updated: 2027-01-02 18:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 57 | 52.6% | 52.8% | -3.54 | -0.062 | +4.49 / -5.12 | 3 |
| control_random | 5677 | 47.6% | 48.9% | -937.72 | -0.165 | +2.92 / -2.96 | 15 |
| fade | 283 | 24.0% | 20.6% | +86.56 | +0.306 | +7.86 / -2.08 | 17 |
| fair_03 | 6359 | 40.2% | 39.5% | +242.13 | +0.038 | +4.74 / -3.13 | 14 |
| fair_10 | 5653 | 38.6% | 35.8% | +1351.21 | +0.239 | +5.26 / -2.92 | 15 |
| fair_fav | 4247 | 69.5% | 66.8% | +970.21 | +0.228 | +3.05 / -6.22 | 6 |
| late_favorite | 1391 | 88.6% | 87.6% | +115.24 | +0.083 | +1.21 / -8.72 | 3 |
| maker_fav | 1225 | 71.9% | 87.3% | -1880.00 | -1.535 | +1.24 / -8.65 | 5 |
| momentum | 1041 | 62.3% | 59.4% | +253.44 | +0.243 | +3.89 / -5.80 | 8 |
| pct_scalp | 3438 | 46.3% | n/a | -610.06 | -0.177 | +1.96 / -2.02 | 11 |
| scalp | 454 | 56.6% | n/a | +50.51 | +0.111 | +1.58 / -1.81 | 9 |
| ALL | 29825 | 50.6% | n/a | -362.02 | -0.012 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
