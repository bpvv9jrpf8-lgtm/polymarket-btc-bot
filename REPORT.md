# BTC 5-min paper trading report

Updated: 2026-12-02 14:20 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 3 | 33.3% | 47.0% | -4.24 | -1.414 | +3.55 / -3.90 | 2 |
| fade | 14 | 14.3% | 22.1% | -11.50 | -0.821 | +8.02 / -2.29 | 8 |
| fair_03 | 143 | 40.6% | 39.6% | +7.81 | +0.055 | +4.69 / -3.11 | 12 |
| fair_10 | 125 | 35.2% | 33.0% | +22.62 | +0.181 | +5.62 / -2.77 | 14 |
| late_favorite | 44 | 93.2% | 87.5% | +24.01 | +0.546 | +1.25 / -9.05 | 1 |
| momentum | 12 | 75.0% | 62.2% | +14.82 | +1.235 | +3.64 / -5.98 | 2 |
| scalp | 6 | 33.3% | n/a | -1.62 | -0.270 | +2.13 / -1.47 | 4 |
| ALL | 347 | 45.2% | n/a | +51.90 | +0.150 | +3.99 / -3.03 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 88 | Win rate: 25% | Total P&L: $-6.31

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -4.98 |
