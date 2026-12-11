# BTC 5m paper trading report

Updated: 2026-12-11 09:25 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 16 | 62.5% | 51.9% | +16.10 | +1.006 | +4.47 / -4.77 | 2 |
| control_random | 1520 | 47.1% | 48.9% | -316.58 | -0.208 | +2.80 / -2.89 | 12 |
| fade | 53 | 17.0% | 21.2% | -24.23 | -0.457 | +7.73 / -2.13 | 8 |
| fair_03 | 1951 | 38.1% | 37.9% | -28.69 | -0.015 | +4.90 / -3.04 | 12 |
| fair_10 | 1711 | 36.6% | 34.2% | +342.02 | +0.200 | +5.45 / -2.83 | 15 |
| fair_fav | 1180 | 70.0% | 67.0% | +297.97 | +0.253 | +3.03 / -6.24 | 6 |
| late_favorite | 429 | 91.1% | 87.4% | +149.31 | +0.348 | +1.23 / -8.74 | 3 |
| maker_fav | 340 | 71.8% | 87.3% | -528.70 | -1.555 | +1.23 / -8.63 | 4 |
| momentum | 452 | 61.7% | 58.9% | +104.02 | +0.230 | +3.94 / -5.75 | 6 |
| pct_scalp | 980 | 47.2% | n/a | -164.26 | -0.168 | +1.97 / -2.09 | 11 |
| scalp | 178 | 53.4% | n/a | +12.17 | +0.068 | +1.63 / -1.72 | 9 |
| ALL | 8810 | 50.0% | n/a | -140.86 | -0.016 | +3.32 / -3.35 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
