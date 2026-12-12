# BTC 5m paper trading report

Updated: 2026-12-12 08:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 17 | 58.8% | 52.5% | +9.85 | +0.580 | +4.47 / -4.98 | 2 |
| control_random | 1696 | 47.0% | 48.4% | -299.12 | -0.176 | +2.84 / -2.85 | 12 |
| fade | 57 | 17.5% | 21.1% | -22.46 | -0.394 | +7.81 / -2.14 | 10 |
| fair_03 | 2138 | 38.5% | 38.2% | -16.08 | -0.008 | +4.87 / -3.06 | 12 |
| fair_10 | 1874 | 36.9% | 34.4% | +394.39 | +0.210 | +5.42 / -2.84 | 15 |
| fair_fav | 1313 | 69.4% | 67.2% | +235.82 | +0.180 | +3.02 / -6.26 | 6 |
| late_favorite | 468 | 91.2% | 87.4% | +166.94 | +0.357 | +1.23 / -8.74 | 3 |
| maker_fav | 374 | 72.7% | 87.3% | -545.40 | -1.458 | +1.23 / -8.64 | 4 |
| momentum | 470 | 61.7% | 59.1% | +98.87 | +0.210 | +3.92 / -5.76 | 6 |
| pct_scalp | 1085 | 46.5% | n/a | -212.01 | -0.195 | +1.97 / -2.08 | 11 |
| scalp | 190 | 54.2% | n/a | +14.04 | +0.074 | +1.60 / -1.73 | 9 |
| ALL | 9682 | 50.0% | n/a | -175.16 | -0.018 | +3.32 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
