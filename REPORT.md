# BTC 5m paper trading report

Updated: 2026-12-10 10:46 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1355 | 48.0% | 49.3% | -224.43 | -0.166 | +2.81 / -2.91 | 12 |
| fade | 50 | 18.0% | 21.3% | -18.03 | -0.361 | +7.73 / -2.14 | 8 |
| fair_03 | 1779 | 37.8% | 37.8% | -71.93 | -0.040 | +4.89 / -3.04 | 12 |
| fair_10 | 1565 | 35.9% | 33.9% | +249.48 | +0.159 | +5.46 / -2.81 | 15 |
| fair_fav | 1065 | 69.9% | 67.0% | +257.18 | +0.241 | +3.03 / -6.23 | 6 |
| late_favorite | 395 | 91.1% | 87.4% | +139.64 | +0.354 | +1.24 / -8.76 | 3 |
| maker_fav | 303 | 72.3% | 87.3% | -455.40 | -1.503 | +1.24 / -8.65 | 4 |
| momentum | 419 | 60.9% | 59.0% | +58.70 | +0.140 | +3.95 / -5.79 | 6 |
| pct_scalp | 882 | 47.2% | n/a | -137.14 | -0.155 | +1.98 / -2.06 | 11 |
| scalp | 171 | 51.5% | n/a | -1.02 | -0.006 | +1.61 / -1.72 | 9 |
| ALL | 8000 | 49.8% | n/a | -186.83 | -0.023 | +3.32 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
