# BTC 5m paper trading report

Updated: 2026-12-05 11:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 10 | 50.0% | 51.1% | -1.59 | -0.159 | +4.21 / -4.53 | 2 |
| control_random | 427 | 50.6% | 51.5% | -50.70 | -0.119 | +2.76 / -3.07 | 7 |
| fade | 28 | 17.9% | 20.7% | -8.85 | -0.316 | +7.87 / -2.09 | 8 |
| fair_03 | 765 | 38.7% | 37.9% | +27.44 | +0.036 | +4.88 / -3.02 | 12 |
| fair_10 | 686 | 32.9% | 33.6% | -70.98 | -0.103 | +5.39 / -2.80 | 15 |
| fair_fav | 381 | 69.8% | 67.3% | +79.45 | +0.209 | +3.01 / -6.27 | 5 |
| late_favorite | 172 | 88.4% | 87.2% | +16.05 | +0.093 | +1.25 / -8.73 | 2 |
| maker_fav | 97 | 74.2% | 87.6% | -129.70 | -1.337 | +1.23 / -8.73 | 3 |
| momentum | 181 | 62.4% | 58.0% | +71.55 | +0.395 | +4.03 / -5.65 | 6 |
| pct_scalp | 277 | 46.6% | n/a | -45.78 | -0.165 | +1.99 / -2.05 | 7 |
| scalp | 59 | 49.2% | n/a | -7.71 | -0.131 | +1.57 / -1.78 | 5 |
| ALL | 3083 | 48.9% | n/a | -120.82 | -0.039 | +3.42 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
