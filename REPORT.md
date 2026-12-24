# BTC 5m paper trading report

Updated: 2026-12-24 20:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 4001 | 47.8% | 48.8% | -548.08 | -0.137 | +2.91 / -2.93 | 15 |
| fade | 180 | 26.1% | 20.6% | +92.34 | +0.513 | +7.84 / -2.08 | 17 |
| fair_03 | 4582 | 40.3% | 39.3% | +294.55 | +0.064 | +4.76 / -3.11 | 14 |
| fair_10 | 4053 | 38.7% | 35.4% | +1155.27 | +0.285 | +5.32 / -2.89 | 15 |
| fair_fav | 3027 | 69.7% | 67.1% | +656.39 | +0.217 | +3.02 / -6.23 | 6 |
| late_favorite | 1015 | 88.8% | 87.6% | +99.88 | +0.098 | +1.21 / -8.70 | 3 |
| maker_fav | 880 | 71.8% | 87.3% | -1361.30 | -1.547 | +1.24 / -8.65 | 5 |
| momentum | 840 | 61.1% | 59.8% | +67.17 | +0.080 | +3.87 / -5.86 | 8 |
| pct_scalp | 2463 | 46.3% | n/a | -474.45 | -0.193 | +1.96 / -2.05 | 11 |
| scalp | 346 | 54.3% | n/a | +12.71 | +0.037 | +1.61 / -1.84 | 9 |
| ALL | 21432 | 50.8% | n/a | -13.06 | -0.001 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
