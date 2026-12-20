# BTC 5m paper trading report

Updated: 2026-12-20 13:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 3174 | 48.0% | 49.0% | -410.43 | -0.129 | +2.91 / -2.93 | 15 |
| fade | 145 | 28.3% | 20.6% | +106.72 | +0.736 | +7.82 / -2.06 | 10 |
| fair_03 | 3702 | 39.6% | 38.9% | +101.45 | +0.027 | +4.82 / -3.11 | 14 |
| fair_10 | 3271 | 37.6% | 35.2% | +671.86 | +0.205 | +5.36 / -2.91 | 15 |
| fair_fav | 2397 | 69.0% | 67.1% | +359.09 | +0.150 | +3.01 / -6.22 | 6 |
| late_favorite | 817 | 88.6% | 87.6% | +63.97 | +0.078 | +1.21 / -8.72 | 3 |
| maker_fav | 716 | 71.2% | 87.3% | -1150.50 | -1.607 | +1.24 / -8.65 | 5 |
| momentum | 709 | 60.6% | 59.7% | +35.51 | +0.050 | +3.87 / -5.84 | 8 |
| pct_scalp | 1979 | 46.1% | n/a | -392.75 | -0.198 | +1.97 / -2.06 | 11 |
| scalp | 293 | 53.9% | n/a | +5.48 | +0.019 | +1.61 / -1.84 | 9 |
| ALL | 17237 | 50.3% | n/a | -612.59 | -0.036 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
