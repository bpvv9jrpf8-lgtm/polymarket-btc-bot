# BTC 5m paper trading report

Updated: 2026-12-04 12:55 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 6 | 33.3% | 51.7% | -11.30 | -1.883 | +3.85 / -4.75 | 2 |
| control_random | 230 | 50.0% | 52.8% | -71.38 | -0.310 | +2.66 / -3.28 | 7 |
| fade | 26 | 15.4% | 20.7% | -14.78 | -0.568 | +7.97 / -2.12 | 8 |
| fair_03 | 556 | 38.8% | 37.8% | +35.49 | +0.064 | +4.89 / -3.00 | 12 |
| fair_10 | 499 | 32.3% | 33.1% | -60.63 | -0.122 | +5.46 / -2.78 | 15 |
| fair_fav | 237 | 68.8% | 67.5% | +19.38 | +0.082 | +2.96 / -6.25 | 5 |
| late_favorite | 120 | 88.3% | 87.4% | +8.38 | +0.070 | +1.24 / -8.78 | 2 |
| maker_fav | 48 | 72.9% | 88.4% | -74.30 | -1.548 | +1.17 / -8.85 | 2 |
| momentum | 106 | 61.3% | 58.9% | +20.16 | +0.190 | +3.88 / -5.66 | 4 |
| pct_scalp | 145 | 49.0% | n/a | -21.83 | -0.151 | +1.93 / -2.14 | 7 |
| scalp | 38 | 42.1% | n/a | -15.94 | -0.420 | +1.62 / -1.90 | 5 |
| ALL | 2011 | 47.4% | n/a | -186.76 | -0.093 | +3.51 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
