# BTC 5m paper trading report

Updated: 2026-12-03 07:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 20.0% | 50.4% | -15.45 | -3.089 | +3.55 / -4.75 | 2 |
| fade | 23 | 13.0% | 20.4% | -17.77 | -0.773 | +8.10 / -2.10 | 8 |
| fair_03 | 296 | 41.6% | 38.6% | +77.01 | +0.260 | +4.91 / -3.04 | 12 |
| fair_10 | 262 | 34.4% | 32.3% | +44.44 | +0.170 | +5.77 / -2.76 | 14 |
| fair_fav | 68 | 63.2% | 67.8% | -34.21 | -0.503 | +2.87 / -6.31 | 4 |
| late_favorite | 73 | 89.0% | 87.4% | +10.64 | +0.146 | +1.26 / -8.88 | 2 |
| momentum | 26 | 73.1% | 59.9% | +32.95 | +1.267 | +3.77 / -5.52 | 2 |
| scalp | 15 | 46.7% | n/a | -2.66 | -0.177 | +2.08 / -2.15 | 5 |
| ALL | 768 | 45.7% | n/a | +94.96 | +0.124 | +4.11 / -3.23 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
