# BTC 5m paper trading report

Updated: 2026-12-16 00:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 24 | 54.2% | 51.8% | +4.51 | +0.188 | +4.47 / -4.88 | 2 |
| control_random | 2279 | 47.0% | 48.8% | -494.39 | -0.217 | +2.84 / -2.93 | 15 |
| fade | 92 | 27.2% | 21.2% | +51.52 | +0.560 | +7.78 / -2.14 | 10 |
| fair_03 | 2752 | 38.8% | 38.7% | -102.21 | -0.037 | +4.82 / -3.11 | 12 |
| fair_10 | 2420 | 36.9% | 35.1% | +327.94 | +0.136 | +5.36 / -2.92 | 15 |
| fair_fav | 1732 | 68.5% | 67.0% | +185.14 | +0.107 | +3.02 / -6.25 | 6 |
| late_favorite | 599 | 89.6% | 87.6% | +106.67 | +0.178 | +1.21 / -8.75 | 3 |
| maker_fav | 503 | 72.0% | 87.3% | -773.20 | -1.537 | +1.24 / -8.66 | 5 |
| momentum | 537 | 60.9% | 59.3% | +58.65 | +0.109 | +3.90 / -5.79 | 8 |
| pct_scalp | 1437 | 46.7% | n/a | -260.56 | -0.181 | +1.96 / -2.05 | 11 |
| scalp | 225 | 55.6% | n/a | +17.64 | +0.078 | +1.58 / -1.80 | 9 |
| ALL | 12600 | 49.8% | n/a | -878.29 | -0.070 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
