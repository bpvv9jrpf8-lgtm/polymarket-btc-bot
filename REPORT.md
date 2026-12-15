# BTC 5m paper trading report

Updated: 2026-12-15 18:20 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 23 | 56.5% | 51.7% | +9.96 | +0.433 | +4.47 / -4.82 | 2 |
| control_random | 2225 | 46.7% | 48.6% | -495.44 | -0.223 | +2.85 / -2.91 | 15 |
| fade | 90 | 26.7% | 21.3% | +45.28 | +0.503 | +7.77 / -2.14 | 10 |
| fair_03 | 2694 | 38.8% | 38.7% | -88.17 | -0.033 | +4.83 / -3.11 | 12 |
| fair_10 | 2371 | 36.9% | 35.0% | +342.83 | +0.145 | +5.37 / -2.91 | 15 |
| fair_fav | 1695 | 68.7% | 67.0% | +204.82 | +0.121 | +3.03 / -6.25 | 6 |
| late_favorite | 586 | 89.6% | 87.6% | +102.73 | +0.175 | +1.21 / -8.75 | 3 |
| maker_fav | 494 | 71.9% | 87.3% | -762.50 | -1.544 | +1.24 / -8.66 | 5 |
| momentum | 528 | 61.0% | 59.3% | +64.89 | +0.123 | +3.90 / -5.78 | 8 |
| pct_scalp | 1407 | 46.8% | n/a | -251.28 | -0.179 | +1.96 / -2.06 | 11 |
| scalp | 222 | 55.4% | n/a | +16.72 | +0.075 | +1.59 / -1.81 | 9 |
| ALL | 12335 | 49.8% | n/a | -810.16 | -0.066 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
