# BTC 5m paper trading report

Updated: 2026-12-25 19:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 4177 | 47.9% | 49.0% | -603.10 | -0.144 | +2.90 / -2.94 | 15 |
| fade | 187 | 26.2% | 20.5% | +99.73 | +0.533 | +7.84 / -2.06 | 17 |
| fair_03 | 4783 | 40.3% | 39.3% | +290.03 | +0.061 | +4.76 / -3.11 | 14 |
| fair_10 | 4225 | 38.7% | 35.5% | +1193.58 | +0.283 | +5.31 / -2.89 | 15 |
| fair_fav | 3160 | 69.8% | 67.1% | +734.79 | +0.233 | +3.02 / -6.22 | 6 |
| late_favorite | 1071 | 89.1% | 87.5% | +139.90 | +0.131 | +1.21 / -8.70 | 3 |
| maker_fav | 922 | 71.8% | 87.3% | -1426.70 | -1.547 | +1.24 / -8.65 | 5 |
| momentum | 868 | 61.3% | 59.8% | +89.92 | +0.104 | +3.86 / -5.85 | 8 |
| pct_scalp | 2560 | 46.6% | n/a | -444.42 | -0.174 | +1.96 / -2.04 | 11 |
| scalp | 356 | 54.5% | n/a | +17.82 | +0.050 | +1.62 / -1.83 | 9 |
| ALL | 22354 | 50.9% | n/a | +84.03 | +0.004 | +3.29 / -3.40 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
