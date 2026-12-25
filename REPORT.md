# BTC 5m paper trading report

Updated: 2026-12-25 02:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 4041 | 47.8% | 48.8% | -564.85 | -0.140 | +2.91 / -2.93 | 15 |
| fade | 182 | 26.4% | 20.6% | +99.08 | +0.544 | +7.83 / -2.07 | 17 |
| fair_03 | 4630 | 40.4% | 39.3% | +315.91 | +0.068 | +4.76 / -3.11 | 14 |
| fair_10 | 4093 | 38.8% | 35.5% | +1185.74 | +0.290 | +5.31 / -2.89 | 15 |
| fair_fav | 3059 | 69.7% | 67.1% | +674.47 | +0.220 | +3.02 / -6.22 | 6 |
| late_favorite | 1025 | 88.9% | 87.6% | +112.84 | +0.110 | +1.21 / -8.70 | 3 |
| maker_fav | 888 | 71.8% | 87.3% | -1370.70 | -1.544 | +1.24 / -8.65 | 5 |
| momentum | 846 | 61.1% | 59.8% | +70.38 | +0.083 | +3.87 / -5.86 | 8 |
| pct_scalp | 2487 | 46.3% | n/a | -481.24 | -0.194 | +1.95 / -2.04 | 11 |
| scalp | 350 | 54.3% | n/a | +10.94 | +0.031 | +1.61 / -1.84 | 9 |
| ALL | 21646 | 50.8% | n/a | +45.06 | +0.002 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
