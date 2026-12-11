# BTC 5m paper trading report

Updated: 2026-12-11 20:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1600 | 47.2% | 48.6% | -279.47 | -0.175 | +2.83 / -2.86 | 12 |
| fade | 53 | 17.0% | 21.2% | -24.23 | -0.457 | +7.73 / -2.13 | 8 |
| fair_03 | 2029 | 38.2% | 37.9% | -23.29 | -0.011 | +4.91 / -3.05 | 12 |
| fair_10 | 1781 | 36.7% | 34.2% | +363.97 | +0.204 | +5.44 / -2.83 | 15 |
| fair_fav | 1235 | 69.6% | 67.1% | +259.49 | +0.210 | +3.03 / -6.26 | 6 |
| late_favorite | 440 | 91.1% | 87.5% | +151.29 | +0.344 | +1.23 / -8.74 | 3 |
| maker_fav | 352 | 72.2% | 87.3% | -532.80 | -1.514 | +1.23 / -8.64 | 4 |
| momentum | 461 | 61.8% | 59.0% | +105.80 | +0.229 | +3.93 / -5.76 | 6 |
| pct_scalp | 1024 | 47.0% | n/a | -187.21 | -0.183 | +1.97 / -2.09 | 11 |
| scalp | 181 | 53.0% | n/a | +11.40 | +0.063 | +1.63 / -1.71 | 9 |
| ALL | 9172 | 49.9% | n/a | -138.95 | -0.015 | +3.33 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
