# BTC 5m paper trading report

Updated: 2026-12-10 22:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1431 | 47.6% | 49.2% | -274.10 | -0.192 | +2.81 / -2.91 | 12 |
| fade | 51 | 17.6% | 21.3% | -20.16 | -0.395 | +7.73 / -2.14 | 8 |
| fair_03 | 1864 | 37.9% | 38.0% | -89.72 | -0.048 | +4.88 / -3.05 | 12 |
| fair_10 | 1636 | 36.1% | 34.1% | +249.88 | +0.153 | +5.45 / -2.83 | 15 |
| fair_fav | 1120 | 69.6% | 66.9% | +245.95 | +0.220 | +3.04 / -6.23 | 6 |
| late_favorite | 407 | 90.9% | 87.4% | +134.37 | +0.330 | +1.24 / -8.76 | 3 |
| maker_fav | 320 | 71.9% | 87.3% | -493.80 | -1.543 | +1.23 / -8.63 | 4 |
| momentum | 440 | 60.9% | 58.8% | +71.79 | +0.163 | +3.96 / -5.75 | 6 |
| pct_scalp | 929 | 47.6% | n/a | -130.12 | -0.140 | +1.99 / -2.07 | 11 |
| scalp | 176 | 52.8% | n/a | +9.44 | +0.054 | +1.64 / -1.72 | 9 |
| ALL | 8390 | 49.8% | n/a | -280.37 | -0.033 | +3.32 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
