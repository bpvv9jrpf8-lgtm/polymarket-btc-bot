# BTC 5m paper trading report

Updated: 2026-12-21 18:00 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 40 | 50.0% | 53.2% | -14.79 | -0.370 | +4.29 / -5.03 | 2 |
| control_random | 3410 | 47.8% | 48.8% | -461.65 | -0.135 | +2.93 / -2.94 | 15 |
| fade | 154 | 26.6% | 20.7% | +85.49 | +0.555 | +7.82 / -2.08 | 12 |
| fair_03 | 3961 | 39.8% | 39.0% | +162.27 | +0.041 | +4.81 / -3.12 | 14 |
| fair_10 | 3502 | 37.9% | 35.2% | +788.31 | +0.225 | +5.36 / -2.91 | 15 |
| fair_fav | 2578 | 68.8% | 67.0% | +359.09 | +0.139 | +3.02 / -6.23 | 6 |
| late_favorite | 877 | 88.4% | 87.6% | +44.37 | +0.051 | +1.20 / -8.71 | 3 |
| maker_fav | 771 | 71.1% | 87.3% | -1247.80 | -1.618 | +1.24 / -8.64 | 5 |
| momentum | 750 | 60.7% | 59.7% | +34.42 | +0.046 | +3.87 / -5.86 | 8 |
| pct_scalp | 2134 | 46.0% | n/a | -458.71 | -0.215 | +1.96 / -2.07 | 11 |
| scalp | 310 | 54.5% | n/a | +6.76 | +0.022 | +1.59 / -1.86 | 9 |
| ALL | 18487 | 50.3% | n/a | -702.22 | -0.038 | +3.31 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
