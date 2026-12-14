# BTC 5m paper trading report

Updated: 2026-12-14 05:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 23 | 56.5% | 51.7% | +9.96 | +0.433 | +4.47 / -4.82 | 2 |
| control_random | 2091 | 46.6% | 48.6% | -497.55 | -0.238 | +2.83 / -2.91 | 15 |
| fade | 81 | 24.7% | 21.3% | +24.70 | +0.305 | +7.76 / -2.14 | 10 |
| fair_03 | 2554 | 38.5% | 38.8% | -165.37 | -0.065 | +4.82 / -3.13 | 12 |
| fair_10 | 2245 | 36.9% | 35.1% | +315.88 | +0.141 | +5.37 / -2.91 | 15 |
| fair_fav | 1601 | 68.8% | 67.0% | +228.41 | +0.143 | +3.03 / -6.24 | 6 |
| late_favorite | 555 | 90.5% | 87.7% | +142.46 | +0.257 | +1.21 / -8.78 | 3 |
| maker_fav | 461 | 72.5% | 87.3% | -683.70 | -1.483 | +1.24 / -8.65 | 5 |
| momentum | 509 | 61.9% | 59.2% | +112.69 | +0.221 | +3.91 / -5.77 | 6 |
| pct_scalp | 1332 | 46.9% | n/a | -227.04 | -0.170 | +1.96 / -2.05 | 11 |
| scalp | 213 | 54.9% | n/a | +17.44 | +0.082 | +1.58 / -1.75 | 9 |
| ALL | 11665 | 49.8% | n/a | -722.13 | -0.062 | +3.30 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
