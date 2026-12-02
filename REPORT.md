# BTC 5-min paper trading report

Updated: 2026-12-02 20:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 25.0% | 48.2% | -9.49 | -2.374 | +3.55 / -4.35 | 2 |
| fade | 19 | 10.5% | 21.2% | -20.85 | -1.098 | +8.02 / -2.17 | 8 |
| fair_03 | 193 | 39.9% | 38.9% | +12.12 | +0.063 | +4.66 / -2.99 | 12 |
| fair_10 | 169 | 33.7% | 32.0% | +23.42 | +0.139 | +5.67 / -2.68 | 14 |
| late_favorite | 52 | 94.2% | 87.4% | +34.32 | +0.660 | +1.25 / -9.05 | 1 |
| momentum | 17 | 76.5% | 62.4% | +23.08 | +1.358 | +3.62 / -6.00 | 2 |
| scalp | 11 | 45.5% | n/a | -4.02 | -0.366 | +1.87 / -2.23 | 5 |
| ALL | 465 | 43.9% | n/a | +58.57 | +0.126 | +4.02 / -2.92 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 117 | Win rate: 24% | Total P&L: $-8.42

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.09 |
