# BTC 5m paper trading report

Updated: 2026-12-12 19:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 18 | 61.1% | 52.9% | +13.80 | +0.767 | +4.42 / -4.98 | 2 |
| control_random | 1791 | 47.1% | 48.6% | -328.51 | -0.183 | +2.85 / -2.88 | 12 |
| fade | 68 | 20.6% | 21.1% | -5.74 | -0.084 | +7.73 / -2.11 | 10 |
| fair_03 | 2243 | 38.8% | 38.4% | +3.84 | +0.002 | +4.86 / -3.08 | 12 |
| fair_10 | 1966 | 37.2% | 34.7% | +420.47 | +0.214 | +5.42 / -2.87 | 15 |
| fair_fav | 1386 | 69.4% | 67.2% | +244.36 | +0.176 | +3.02 / -6.27 | 6 |
| late_favorite | 490 | 90.8% | 87.5% | +150.20 | +0.307 | +1.23 / -8.79 | 3 |
| maker_fav | 396 | 72.2% | 87.3% | -598.70 | -1.512 | +1.23 / -8.65 | 5 |
| momentum | 478 | 61.7% | 59.1% | +101.58 | +0.213 | +3.92 / -5.77 | 6 |
| pct_scalp | 1147 | 46.6% | n/a | -217.28 | -0.189 | +1.97 / -2.08 | 11 |
| scalp | 195 | 55.4% | n/a | +23.39 | +0.120 | +1.61 / -1.73 | 9 |
| ALL | 10178 | 50.1% | n/a | -192.57 | -0.019 | +3.32 / -3.37 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
