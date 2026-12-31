# BTC 5m paper trading report

Updated: 2026-12-31 08:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 55 | 50.9% | 52.6% | -11.94 | -0.217 | +4.51 / -5.12 | 3 |
| control_random | 5199 | 47.8% | 49.1% | -836.16 | -0.161 | +2.92 / -2.97 | 15 |
| fade | 237 | 24.9% | 20.7% | +91.80 | +0.387 | +7.83 / -2.08 | 17 |
| fair_03 | 5857 | 40.2% | 39.6% | +125.80 | +0.021 | +4.72 / -3.13 | 14 |
| fair_10 | 5185 | 38.6% | 35.9% | +1204.35 | +0.232 | +5.26 / -2.92 | 15 |
| fair_fav | 3916 | 69.5% | 67.0% | +830.25 | +0.212 | +3.04 / -6.23 | 6 |
| late_favorite | 1292 | 88.5% | 87.6% | +93.85 | +0.073 | +1.21 / -8.72 | 3 |
| maker_fav | 1128 | 71.9% | 87.3% | -1733.40 | -1.537 | +1.24 / -8.65 | 5 |
| momentum | 984 | 61.7% | 59.4% | +174.20 | +0.177 | +3.90 / -5.82 | 8 |
| pct_scalp | 3152 | 46.3% | n/a | -579.66 | -0.184 | +1.96 / -2.03 | 11 |
| scalp | 421 | 56.3% | n/a | +45.24 | +0.107 | +1.60 / -1.82 | 9 |
| ALL | 27426 | 50.7% | n/a | -595.67 | -0.022 | +3.29 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
