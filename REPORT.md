# BTC 5m paper trading report

Updated: 2026-12-13 01:10 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 19 | 57.9% | 51.5% | +11.16 | +0.588 | +4.42 / -4.69 | 2 |
| control_random | 1841 | 46.8% | 48.5% | -364.58 | -0.198 | +2.86 / -2.89 | 12 |
| fade | 70 | 20.0% | 21.2% | -10.92 | -0.156 | +7.73 / -2.13 | 10 |
| fair_03 | 2297 | 39.1% | 38.6% | +26.79 | +0.012 | +4.84 / -3.09 | 12 |
| fair_10 | 2015 | 37.5% | 34.8% | +471.91 | +0.234 | +5.39 / -2.86 | 15 |
| fair_fav | 1427 | 69.6% | 67.2% | +280.18 | +0.196 | +3.02 / -6.26 | 6 |
| late_favorite | 507 | 91.1% | 87.6% | +169.64 | +0.335 | +1.22 / -8.79 | 3 |
| maker_fav | 411 | 73.0% | 87.4% | -590.30 | -1.436 | +1.23 / -8.65 | 5 |
| momentum | 484 | 61.8% | 59.2% | +103.00 | +0.213 | +3.91 / -5.77 | 6 |
| pct_scalp | 1177 | 46.9% | n/a | -208.60 | -0.177 | +1.97 / -2.07 | 11 |
| scalp | 199 | 55.3% | n/a | +21.75 | +0.109 | +1.60 / -1.74 | 9 |
| ALL | 10447 | 50.3% | n/a | -89.96 | -0.009 | +3.31 / -3.37 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
