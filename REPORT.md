# BTC 5m paper trading report

Updated: 2026-12-24 03:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 45 | 51.1% | 52.3% | -7.53 | -0.167 | +4.45 / -4.99 | 3 |
| control_random | 3871 | 47.8% | 48.8% | -521.71 | -0.135 | +2.92 / -2.93 | 15 |
| fade | 175 | 26.3% | 20.7% | +91.38 | +0.522 | +7.81 / -2.08 | 17 |
| fair_03 | 4449 | 40.1% | 39.3% | +205.93 | +0.046 | +4.77 / -3.12 | 14 |
| fair_10 | 3943 | 38.5% | 35.5% | +1016.12 | +0.258 | +5.31 / -2.90 | 15 |
| fair_fav | 2937 | 69.6% | 67.0% | +625.80 | +0.213 | +3.03 / -6.23 | 6 |
| late_favorite | 986 | 88.8% | 87.5% | +105.71 | +0.107 | +1.21 / -8.68 | 3 |
| maker_fav | 857 | 72.1% | 87.3% | -1298.90 | -1.516 | +1.24 / -8.65 | 5 |
| momentum | 826 | 60.7% | 59.7% | +37.24 | +0.045 | +3.88 / -5.86 | 8 |
| pct_scalp | 2401 | 46.4% | n/a | -452.63 | -0.189 | +1.96 / -2.04 | 11 |
| scalp | 343 | 54.5% | n/a | +15.61 | +0.046 | +1.62 / -1.84 | 9 |
| ALL | 20833 | 50.7% | n/a | -182.99 | -0.009 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
