# BTC 5m paper trading report

Updated: 2026-12-19 08:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 34 | 52.9% | 53.3% | -2.99 | -0.088 | +4.32 / -5.05 | 2 |
| control_random | 2923 | 47.8% | 49.0% | -422.98 | -0.145 | +2.87 / -2.91 | 15 |
| fade | 122 | 25.4% | 20.7% | +53.47 | +0.438 | +7.84 / -2.08 | 10 |
| fair_03 | 3455 | 39.0% | 38.7% | -32.34 | -0.009 | +4.82 / -3.09 | 14 |
| fair_10 | 3048 | 36.9% | 34.9% | +487.98 | +0.160 | +5.38 / -2.89 | 15 |
| fair_fav | 2210 | 69.0% | 67.0% | +345.23 | +0.156 | +3.02 / -6.23 | 6 |
| late_favorite | 773 | 88.9% | 87.7% | +77.11 | +0.100 | +1.20 / -8.72 | 3 |
| maker_fav | 660 | 71.1% | 87.3% | -1070.30 | -1.622 | +1.24 / -8.65 | 5 |
| momentum | 683 | 60.9% | 59.7% | +48.31 | +0.071 | +3.88 / -5.86 | 8 |
| pct_scalp | 1829 | 46.5% | n/a | -338.96 | -0.185 | +1.97 / -2.06 | 11 |
| scalp | 281 | 53.7% | n/a | -5.16 | -0.018 | +1.56 / -1.85 | 9 |
| ALL | 16018 | 50.0% | n/a | -860.64 | -0.054 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
