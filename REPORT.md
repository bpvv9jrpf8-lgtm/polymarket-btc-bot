# BTC 5m paper trading report

Updated: 2026-12-11 03:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1473 | 47.4% | 49.0% | -282.95 | -0.192 | +2.80 / -2.89 | 12 |
| fade | 52 | 17.3% | 21.2% | -22.20 | -0.427 | +7.73 / -2.13 | 8 |
| fair_03 | 1905 | 37.8% | 37.8% | -73.61 | -0.039 | +4.90 / -3.04 | 12 |
| fair_10 | 1668 | 36.3% | 34.2% | +277.56 | +0.166 | +5.44 / -2.84 | 15 |
| fair_fav | 1149 | 69.9% | 67.0% | +276.82 | +0.241 | +3.03 / -6.23 | 6 |
| late_favorite | 420 | 91.2% | 87.4% | +149.49 | +0.356 | +1.24 / -8.76 | 3 |
| maker_fav | 330 | 72.1% | 87.3% | -502.20 | -1.522 | +1.23 / -8.63 | 4 |
| momentum | 444 | 61.3% | 58.8% | +86.00 | +0.194 | +3.95 / -5.75 | 6 |
| pct_scalp | 952 | 47.3% | n/a | -146.48 | -0.154 | +1.99 / -2.07 | 11 |
| scalp | 176 | 52.8% | n/a | +9.44 | +0.054 | +1.64 / -1.72 | 9 |
| ALL | 8585 | 49.9% | n/a | -212.02 | -0.025 | +3.32 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
