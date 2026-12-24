# BTC 5m paper trading report

Updated: 2026-12-24 09:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 3918 | 47.7% | 48.8% | -540.38 | -0.138 | +2.91 / -2.92 | 15 |
| fade | 176 | 26.1% | 20.7% | +88.94 | +0.505 | +7.81 / -2.08 | 17 |
| fair_03 | 4492 | 40.2% | 39.3% | +242.86 | +0.054 | +4.76 / -3.12 | 14 |
| fair_10 | 3977 | 38.5% | 35.5% | +1034.95 | +0.260 | +5.31 / -2.90 | 15 |
| fair_fav | 2967 | 69.7% | 67.0% | +657.78 | +0.222 | +3.03 / -6.22 | 6 |
| late_favorite | 993 | 88.7% | 87.6% | +93.76 | +0.094 | +1.21 / -8.69 | 3 |
| maker_fav | 864 | 72.0% | 87.3% | -1320.10 | -1.528 | +1.24 / -8.65 | 5 |
| momentum | 830 | 60.8% | 59.7% | +51.95 | +0.063 | +3.88 / -5.86 | 8 |
| pct_scalp | 2423 | 46.3% | n/a | -459.98 | -0.190 | +1.96 / -2.05 | 11 |
| scalp | 343 | 54.5% | n/a | +15.61 | +0.046 | +1.62 / -1.84 | 9 |
| ALL | 21028 | 50.7% | n/a | -142.16 | -0.007 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
