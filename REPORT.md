# BTC 5m paper trading report

Updated: 2026-12-10 05:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1308 | 48.2% | 49.4% | -202.69 | -0.155 | +2.83 / -2.92 | 12 |
| fade | 45 | 20.0% | 21.2% | -6.95 | -0.154 | +7.73 / -2.13 | 8 |
| fair_03 | 1724 | 38.4% | 38.0% | +5.55 | +0.003 | +4.90 / -3.05 | 12 |
| fair_10 | 1516 | 36.5% | 34.0% | +310.30 | +0.205 | +5.46 / -2.81 | 15 |
| fair_fav | 1031 | 69.7% | 67.0% | +236.37 | +0.229 | +3.03 / -6.23 | 6 |
| late_favorite | 382 | 90.8% | 87.4% | +122.36 | +0.320 | +1.24 / -8.76 | 3 |
| maker_fav | 289 | 70.9% | 87.3% | -471.80 | -1.633 | +1.24 / -8.65 | 4 |
| momentum | 409 | 61.1% | 59.0% | +65.37 | +0.160 | +3.96 / -5.82 | 6 |
| pct_scalp | 849 | 46.4% | n/a | -158.82 | -0.187 | +1.98 / -2.06 | 11 |
| scalp | 168 | 51.2% | n/a | -4.88 | -0.029 | +1.60 / -1.74 | 9 |
| ALL | 7737 | 50.0% | n/a | -89.10 | -0.012 | +3.34 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
