# BTC 5-min paper trading report

Updated: 2026-12-02 22:06 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 4 | 25.0% | 48.2% | -9.49 | -2.374 | +3.55 / -4.35 | 2 |
| fade | 19 | 10.5% | 21.2% | -20.85 | -1.098 | +8.02 / -2.17 | 8 |
| fair_03 | 210 | 40.0% | 37.8% | +38.26 | +0.182 | +4.87 / -2.95 | 12 |
| fair_10 | 184 | 34.8% | 31.7% | +49.99 | +0.272 | +5.80 / -2.68 | 14 |
| fair_fav | 12 | 58.3% | 72.2% | -17.06 | -1.422 | +2.10 / -6.35 | 1 |
| late_favorite | 54 | 94.4% | 87.5% | +36.18 | +0.670 | +1.24 / -9.05 | 1 |
| momentum | 19 | 73.7% | 60.2% | +24.79 | +1.305 | +3.65 / -5.27 | 2 |
| scalp | 11 | 45.5% | n/a | -4.02 | -0.366 | +1.87 / -2.23 | 5 |
| ALL | 513 | 44.4% | n/a | +97.81 | +0.191 | +4.12 / -2.95 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
