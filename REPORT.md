# BTC 5-min paper trading report

Updated: 2026-12-02 08:40 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 33.3% | 47.0% | -4.24 | -1.414 | +3.55 / -3.90 | 2 |
| fade | 6 | 16.7% | 23.7% | -4.43 | -0.738 | +7.36 / -2.36 | 3 |
| fair_03 | 94 | 42.6% | 40.2% | +18.25 | +0.194 | +4.51 / -3.00 | 12 |
| fair_10 | 83 | 38.6% | 33.3% | +40.09 | +0.483 | +5.45 / -2.63 | 10 |
| late_favorite | 37 | 97.3% | 87.5% | +35.56 | +0.961 | +1.23 / -8.72 | 1 |
| momentum | 12 | 75.0% | 62.2% | +14.82 | +1.235 | +3.64 / -5.98 | 2 |
| scalp | 5 | 40.0% | n/a | +0.46 | +0.092 | +2.13 / -1.27 | 3 |
| ALL | 240 | 50.4% | n/a | +100.52 | +0.419 | +3.69 / -2.91 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 59 | Win rate: 27% | Total P&L: $-2.23

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -0.90 |
