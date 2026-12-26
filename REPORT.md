# BTC 5m paper trading report

Updated: 2026-12-26 07:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 47 | 51.1% | 52.5% | -9.03 | -0.192 | +4.46 / -5.05 | 3 |
| control_random | 4273 | 47.9% | 49.1% | -650.79 | -0.152 | +2.89 / -2.95 | 15 |
| fade | 192 | 25.5% | 20.6% | +87.64 | +0.456 | +7.84 / -2.07 | 17 |
| fair_03 | 4881 | 40.4% | 39.3% | +312.55 | +0.064 | +4.75 / -3.11 | 14 |
| fair_10 | 4316 | 38.6% | 35.5% | +1164.37 | +0.270 | +5.30 / -2.89 | 15 |
| fair_fav | 3230 | 69.7% | 67.0% | +728.53 | +0.226 | +3.03 / -6.22 | 6 |
| late_favorite | 1091 | 89.2% | 87.5% | +155.73 | +0.143 | +1.21 / -8.69 | 3 |
| maker_fav | 938 | 71.6% | 87.3% | -1465.70 | -1.563 | +1.24 / -8.65 | 5 |
| momentum | 881 | 61.3% | 59.8% | +93.18 | +0.106 | +3.86 / -5.84 | 8 |
| pct_scalp | 2619 | 46.7% | n/a | -450.68 | -0.172 | +1.96 / -2.03 | 11 |
| scalp | 363 | 54.3% | n/a | +16.08 | +0.044 | +1.62 / -1.82 | 9 |
| ALL | 22831 | 50.9% | n/a | -18.12 | -0.001 | +3.29 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
