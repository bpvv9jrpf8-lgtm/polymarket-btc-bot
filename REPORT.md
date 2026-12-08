# BTC 5m paper trading report

Updated: 2026-12-08 07:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 11 | 54.5% | 51.1% | +3.26 | +0.296 | +4.32 / -4.53 | 2 |
| control_random | 961 | 47.1% | 48.9% | -197.23 | -0.205 | +2.81 / -2.89 | 12 |
| fade | 40 | 20.0% | 21.1% | -5.87 | -0.147 | +7.74 / -2.12 | 8 |
| fair_03 | 1363 | 38.8% | 38.0% | +59.78 | +0.044 | +4.89 / -3.03 | 12 |
| fair_10 | 1208 | 36.0% | 33.8% | +215.16 | +0.178 | +5.47 / -2.80 | 15 |
| fair_fav | 783 | 69.3% | 66.7% | +175.28 | +0.224 | +3.07 / -6.22 | 6 |
| late_favorite | 295 | 91.2% | 87.3% | +107.58 | +0.365 | +1.25 / -8.75 | 2 |
| maker_fav | 214 | 70.6% | 87.3% | -357.30 | -1.670 | +1.24 / -8.65 | 4 |
| momentum | 339 | 60.5% | 58.7% | +42.06 | +0.124 | +3.99 / -5.79 | 6 |
| pct_scalp | 651 | 47.5% | n/a | -91.09 | -0.140 | +1.99 / -2.06 | 7 |
| scalp | 130 | 50.0% | n/a | -18.94 | -0.146 | +1.54 / -1.84 | 9 |
| ALL | 5995 | 49.6% | n/a | -67.32 | -0.011 | +3.38 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
