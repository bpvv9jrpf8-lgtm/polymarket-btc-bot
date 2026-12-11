# BTC 5m paper trading report

Updated: 2026-12-11 15:05 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1555 | 47.3% | 48.9% | -304.74 | -0.196 | +2.80 / -2.89 | 12 |
| fade | 53 | 17.0% | 21.2% | -24.23 | -0.457 | +7.73 / -2.13 | 8 |
| fair_03 | 1989 | 38.2% | 37.9% | -31.17 | -0.016 | +4.90 / -3.05 | 12 |
| fair_10 | 1746 | 36.8% | 34.3% | +380.62 | +0.218 | +5.45 / -2.83 | 15 |
| fair_fav | 1208 | 70.0% | 67.1% | +301.23 | +0.249 | +3.03 / -6.25 | 6 |
| late_favorite | 435 | 91.3% | 87.4% | +156.28 | +0.359 | +1.23 / -8.74 | 3 |
| maker_fav | 346 | 72.3% | 87.3% | -520.20 | -1.503 | +1.23 / -8.63 | 4 |
| momentum | 456 | 62.1% | 59.0% | +116.34 | +0.255 | +3.93 / -5.75 | 6 |
| pct_scalp | 1004 | 46.9% | n/a | -185.97 | -0.185 | +1.97 / -2.09 | 11 |
| scalp | 179 | 53.6% | n/a | +13.80 | +0.077 | +1.63 / -1.72 | 9 |
| ALL | 8987 | 50.1% | n/a | -81.95 | -0.009 | +3.32 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
