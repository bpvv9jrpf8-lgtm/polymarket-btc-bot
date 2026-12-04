# BTC 5m paper trading report

Updated: 2026-12-04 01:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 20.0% | 50.4% | -15.45 | -3.089 | +3.55 / -4.75 | 2 |
| control_random | 130 | 46.2% | 51.2% | -69.21 | -0.532 | +2.79 / -3.38 | 5 |
| fade | 24 | 12.5% | 20.5% | -19.90 | -0.829 | +8.10 / -2.11 | 8 |
| fair_03 | 447 | 40.0% | 38.0% | +76.13 | +0.170 | +4.98 / -3.04 | 12 |
| fair_10 | 405 | 33.6% | 33.2% | -0.22 | -0.001 | +5.53 / -2.80 | 15 |
| fair_fav | 165 | 64.2% | 66.9% | -51.05 | -0.309 | +2.99 / -6.24 | 5 |
| late_favorite | 101 | 89.1% | 87.5% | +14.03 | +0.139 | +1.24 / -8.90 | 2 |
| maker_fav | 27 | 70.4% | 88.1% | -47.80 | -1.770 | +1.18 / -8.79 | 1 |
| momentum | 77 | 58.4% | 58.6% | -4.93 | -0.064 | +3.95 / -5.71 | 4 |
| pct_scalp | 85 | 48.2% | n/a | -16.00 | -0.188 | +1.89 / -2.12 | 7 |
| scalp | 24 | 33.3% | n/a | -14.05 | -0.585 | +2.04 / -1.90 | 5 |
| ALL | 1490 | 46.2% | n/a | -148.45 | -0.100 | +3.72 / -3.38 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
