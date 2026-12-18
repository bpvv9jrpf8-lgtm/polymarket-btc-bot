# BTC 5m paper trading report

Updated: 2026-12-18 15:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 31 | 54.8% | 52.4% | +6.06 | +0.195 | +4.36 / -4.86 | 2 |
| control_random | 2793 | 47.8% | 49.0% | -430.35 | -0.154 | +2.88 / -2.93 | 15 |
| fade | 114 | 25.4% | 20.8% | +49.33 | +0.433 | +7.84 / -2.09 | 10 |
| fair_03 | 3307 | 39.2% | 38.7% | +27.18 | +0.008 | +4.84 / -3.10 | 14 |
| fair_10 | 2913 | 37.1% | 35.0% | +499.33 | +0.171 | +5.38 / -2.90 | 15 |
| fair_fav | 2110 | 68.8% | 66.9% | +303.08 | +0.144 | +3.03 / -6.23 | 6 |
| late_favorite | 740 | 88.6% | 87.6% | +59.70 | +0.081 | +1.21 / -8.72 | 3 |
| maker_fav | 621 | 70.9% | 87.3% | -1018.80 | -1.641 | +1.24 / -8.65 | 5 |
| momentum | 655 | 60.9% | 59.7% | +48.86 | +0.075 | +3.87 / -5.84 | 8 |
| pct_scalp | 1746 | 46.4% | n/a | -336.98 | -0.193 | +1.96 / -2.06 | 11 |
| scalp | 269 | 54.6% | n/a | +8.61 | +0.032 | +1.57 / -1.82 | 9 |
| ALL | 15299 | 50.1% | n/a | -783.98 | -0.051 | +3.31 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
