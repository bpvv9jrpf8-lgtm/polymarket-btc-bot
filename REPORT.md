# BTC 5m paper trading report

Updated: 2026-12-23 10:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 3740 | 47.6% | 48.7% | -535.60 | -0.143 | +2.93 / -2.93 | 15 |
| fade | 171 | 25.7% | 20.7% | +80.42 | +0.470 | +7.81 / -2.07 | 17 |
| fair_03 | 4306 | 40.0% | 39.1% | +191.26 | +0.044 | +4.80 / -3.12 | 14 |
| fair_10 | 3814 | 38.1% | 35.3% | +942.92 | +0.247 | +5.35 / -2.90 | 15 |
| fair_fav | 2829 | 69.1% | 66.9% | +498.82 | +0.176 | +3.03 / -6.23 | 6 |
| late_favorite | 951 | 88.6% | 87.6% | +78.66 | +0.083 | +1.21 / -8.69 | 3 |
| maker_fav | 832 | 71.9% | 87.3% | -1280.30 | -1.539 | +1.24 / -8.65 | 5 |
| momentum | 811 | 60.4% | 59.7% | +19.46 | +0.024 | +3.88 / -5.86 | 8 |
| pct_scalp | 2332 | 46.1% | n/a | -464.57 | -0.199 | +1.96 / -2.04 | 11 |
| scalp | 334 | 54.8% | n/a | +14.69 | +0.044 | +1.61 / -1.85 | 9 |
| ALL | 20165 | 50.4% | n/a | -461.76 | -0.023 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
