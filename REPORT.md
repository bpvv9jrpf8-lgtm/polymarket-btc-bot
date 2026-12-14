# BTC 5m paper trading report

Updated: 2026-12-14 00:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 23 | 56.5% | 51.7% | +9.96 | +0.433 | +4.47 / -4.82 | 2 |
| control_random | 2037 | 46.5% | 48.6% | -477.99 | -0.235 | +2.85 / -2.92 | 15 |
| fade | 81 | 24.7% | 21.3% | +24.70 | +0.305 | +7.76 / -2.14 | 10 |
| fair_03 | 2501 | 38.8% | 38.9% | -106.63 | -0.043 | +4.82 / -3.13 | 12 |
| fair_10 | 2201 | 37.0% | 35.2% | +326.14 | +0.148 | +5.36 / -2.92 | 15 |
| fair_fav | 1568 | 68.6% | 67.0% | +193.84 | +0.124 | +3.03 / -6.24 | 6 |
| late_favorite | 546 | 90.5% | 87.6% | +142.84 | +0.262 | +1.21 / -8.79 | 3 |
| maker_fav | 451 | 72.3% | 87.3% | -677.50 | -1.502 | +1.24 / -8.66 | 5 |
| momentum | 502 | 62.2% | 59.2% | +124.83 | +0.249 | +3.91 / -5.76 | 6 |
| pct_scalp | 1308 | 46.6% | n/a | -240.66 | -0.184 | +1.96 / -2.06 | 11 |
| scalp | 212 | 54.7% | n/a | +15.92 | +0.075 | +1.58 / -1.75 | 9 |
| ALL | 11430 | 49.9% | n/a | -664.56 | -0.058 | +3.30 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
