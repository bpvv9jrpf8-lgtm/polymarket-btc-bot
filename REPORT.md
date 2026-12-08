# BTC 5m paper trading report

Updated: 2026-12-08 13:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 13 | 61.5% | 50.8% | +13.26 | +1.020 | +4.49 / -4.53 | 2 |
| control_random | 1013 | 47.3% | 48.9% | -196.93 | -0.194 | +2.82 / -2.90 | 12 |
| fade | 40 | 20.0% | 21.1% | -5.87 | -0.147 | +7.74 / -2.12 | 8 |
| fair_03 | 1417 | 38.7% | 37.9% | +48.76 | +0.034 | +4.89 / -3.03 | 12 |
| fair_10 | 1256 | 36.0% | 33.9% | +219.08 | +0.174 | +5.46 / -2.80 | 15 |
| fair_fav | 818 | 69.2% | 66.8% | +162.95 | +0.199 | +3.05 / -6.21 | 6 |
| late_favorite | 309 | 91.6% | 87.3% | +125.65 | +0.407 | +1.25 / -8.75 | 2 |
| maker_fav | 224 | 71.4% | 87.2% | -353.60 | -1.579 | +1.25 / -8.64 | 4 |
| momentum | 348 | 60.1% | 58.8% | +26.82 | +0.077 | +3.98 / -5.79 | 6 |
| pct_scalp | 682 | 47.1% | n/a | -108.20 | -0.159 | +1.98 / -2.06 | 7 |
| scalp | 137 | 48.9% | n/a | -20.40 | -0.149 | +1.57 / -1.80 | 9 |
| ALL | 6257 | 49.6% | n/a | -88.49 | -0.014 | +3.37 / -3.34 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
