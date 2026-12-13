# BTC 5m paper trading report

Updated: 2026-12-13 12:40 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 21 | 57.1% | 51.1% | +11.56 | +0.550 | +4.47 / -4.68 | 2 |
| control_random | 1934 | 46.6% | 48.6% | -444.42 | -0.230 | +2.85 / -2.92 | 15 |
| fade | 78 | 23.1% | 21.2% | +11.91 | +0.153 | +7.79 / -2.14 | 10 |
| fair_03 | 2397 | 39.0% | 38.8% | -44.56 | -0.019 | +4.83 / -3.12 | 12 |
| fair_10 | 2107 | 37.2% | 35.1% | +369.17 | +0.175 | +5.37 / -2.90 | 15 |
| fair_fav | 1503 | 69.3% | 67.0% | +273.91 | +0.182 | +3.04 / -6.25 | 6 |
| late_favorite | 527 | 91.1% | 87.6% | +172.13 | +0.327 | +1.22 / -8.80 | 3 |
| maker_fav | 436 | 73.2% | 87.3% | -618.00 | -1.417 | +1.24 / -8.66 | 5 |
| momentum | 491 | 61.9% | 59.2% | +111.86 | +0.228 | +3.91 / -5.76 | 6 |
| pct_scalp | 1243 | 47.0% | n/a | -212.78 | -0.171 | +1.97 / -2.07 | 11 |
| scalp | 204 | 55.4% | n/a | +21.70 | +0.106 | +1.60 / -1.75 | 9 |
| ALL | 10941 | 50.2% | n/a | -347.53 | -0.032 | +3.30 / -3.39 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
