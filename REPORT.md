# BTC 5m paper trading report

Updated: 2026-12-10 16:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1389 | 47.8% | 49.3% | -255.63 | -0.184 | +2.80 / -2.92 | 12 |
| fade | 50 | 18.0% | 21.3% | -18.03 | -0.361 | +7.73 / -2.14 | 8 |
| fair_03 | 1813 | 37.9% | 38.0% | -79.63 | -0.044 | +4.88 / -3.06 | 12 |
| fair_10 | 1595 | 36.0% | 34.0% | +249.32 | +0.156 | +5.45 / -2.82 | 15 |
| fair_fav | 1091 | 69.8% | 66.9% | +259.28 | +0.238 | +3.04 / -6.23 | 6 |
| late_favorite | 403 | 90.8% | 87.4% | +129.76 | +0.322 | +1.24 / -8.76 | 3 |
| maker_fav | 311 | 72.3% | 87.3% | -464.60 | -1.494 | +1.24 / -8.64 | 4 |
| momentum | 431 | 60.8% | 58.8% | +65.93 | +0.153 | +3.96 / -5.74 | 6 |
| pct_scalp | 906 | 47.6% | n/a | -128.51 | -0.142 | +1.98 / -2.07 | 11 |
| scalp | 175 | 52.6% | n/a | +5.92 | +0.034 | +1.62 / -1.72 | 9 |
| ALL | 8180 | 49.9% | n/a | -220.09 | -0.027 | +3.32 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
