# BTC 5m paper trading report

Updated: 2026-12-28 17:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4699 | 47.8% | 49.0% | -724.50 | -0.154 | +2.91 / -2.95 | 15 |
| fade | 211 | 26.1% | 20.6% | +107.39 | +0.509 | +7.82 / -2.07 | 17 |
| fair_03 | 5311 | 40.4% | 39.6% | +220.37 | +0.041 | +4.73 / -3.14 | 14 |
| fair_10 | 4703 | 38.7% | 35.9% | +1155.66 | +0.246 | +5.27 / -2.93 | 15 |
| fair_fav | 3535 | 69.5% | 67.0% | +730.46 | +0.207 | +3.04 / -6.24 | 6 |
| late_favorite | 1181 | 88.8% | 87.6% | +122.66 | +0.104 | +1.21 / -8.72 | 3 |
| maker_fav | 1023 | 71.7% | 87.2% | -1584.30 | -1.549 | +1.25 / -8.64 | 5 |
| momentum | 914 | 61.5% | 59.7% | +116.77 | +0.128 | +3.87 / -5.84 | 8 |
| pct_scalp | 2870 | 46.5% | n/a | -514.26 | -0.179 | +1.96 / -2.04 | 11 |
| scalp | 388 | 55.2% | n/a | +26.89 | +0.069 | +1.60 / -1.81 | 9 |
| ALL | 24886 | 50.8% | n/a | -352.48 | -0.014 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
