# BTC 5m paper trading report

Updated: 2026-12-03 19:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 5 | 20.0% | 50.4% | -15.45 | -3.089 | +3.55 / -4.75 | 2 |
| control_random | 83 | 48.2% | 53.5% | -46.37 | -0.559 | +2.53 / -3.43 | 4 |
| fade | 23 | 13.0% | 20.4% | -17.77 | -0.773 | +8.10 / -2.10 | 8 |
| fair_03 | 395 | 40.5% | 38.1% | +78.06 | +0.198 | +4.94 / -3.03 | 12 |
| fair_10 | 357 | 33.9% | 33.0% | +18.00 | +0.050 | +5.55 / -2.77 | 15 |
| fair_fav | 129 | 65.9% | 67.3% | -24.35 | -0.189 | +2.98 / -6.30 | 4 |
| late_favorite | 92 | 89.1% | 87.5% | +13.22 | +0.144 | +1.24 / -8.88 | 2 |
| maker_fav | 21 | 71.4% | 88.1% | -35.10 | -1.671 | +1.13 / -8.68 | 1 |
| momentum | 57 | 61.4% | 59.5% | +7.94 | +0.139 | +3.82 / -5.72 | 4 |
| pct_scalp | 51 | 45.1% | n/a | -13.27 | -0.260 | +1.99 / -2.11 | 4 |
| scalp | 20 | 40.0% | n/a | -7.86 | -0.393 | +2.04 / -2.01 | 5 |
| ALL | 1233 | 46.5% | n/a | -42.94 | -0.035 | +3.77 / -3.33 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
