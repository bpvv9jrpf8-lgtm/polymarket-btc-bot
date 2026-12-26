# BTC 5m paper trading report

Updated: 2026-12-26 01:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 47 | 51.1% | 52.5% | -9.03 | -0.192 | +4.46 / -5.05 | 3 |
| control_random | 4222 | 47.9% | 49.0% | -603.90 | -0.143 | +2.90 / -2.94 | 15 |
| fade | 191 | 25.7% | 20.6% | +90.08 | +0.472 | +7.84 / -2.07 | 17 |
| fair_03 | 4831 | 40.3% | 39.3% | +294.44 | +0.061 | +4.76 / -3.11 | 14 |
| fair_10 | 4269 | 38.6% | 35.5% | +1175.16 | +0.275 | +5.31 / -2.89 | 15 |
| fair_fav | 3193 | 69.7% | 67.1% | +712.69 | +0.223 | +3.02 / -6.22 | 6 |
| late_favorite | 1079 | 89.2% | 87.5% | +150.90 | +0.140 | +1.21 / -8.70 | 3 |
| maker_fav | 929 | 71.8% | 87.3% | -1438.50 | -1.548 | +1.24 / -8.65 | 5 |
| momentum | 872 | 61.0% | 59.8% | +65.42 | +0.075 | +3.86 / -5.85 | 8 |
| pct_scalp | 2589 | 46.6% | n/a | -447.17 | -0.173 | +1.96 / -2.04 | 11 |
| scalp | 359 | 54.0% | n/a | +12.72 | +0.035 | +1.62 / -1.83 | 9 |
| ALL | 22581 | 50.8% | n/a | +2.81 | +0.000 | +3.29 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
