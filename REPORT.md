# BTC 5-min paper trading report

Updated: 2026-12-03 07:13 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 20.0% | 50.4% | -15.45 | -3.089 | +3.55 / -4.75 | 2 |
| fade | 23 | 13.0% | 20.4% | -17.77 | -0.773 | +8.10 / -2.10 | 8 |
| fair_03 | 291 | 41.6% | 38.7% | +71.81 | +0.247 | +4.88 / -3.05 | 12 |
| fair_10 | 257 | 34.6% | 32.3% | +50.95 | +0.198 | +5.77 / -2.75 | 14 |
| fair_fav | 67 | 62.7% | 67.6% | -35.97 | -0.537 | +2.90 / -6.31 | 4 |
| late_favorite | 72 | 90.3% | 87.3% | +19.76 | +0.274 | +1.26 / -8.85 | 1 |
| momentum | 25 | 72.0% | 59.9% | +29.10 | +1.164 | +3.76 / -5.52 | 2 |
| scalp | 15 | 46.7% | n/a | -2.66 | -0.177 | +2.08 / -2.15 | 5 |
| ALL | 755 | 45.8% | n/a | +99.77 | +0.132 | +4.10 / -3.22 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
