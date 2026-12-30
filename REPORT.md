# BTC 5m paper trading report

Updated: 2026-12-30 09:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 53 | 49.1% | 52.5% | -21.13 | -0.399 | +4.51 / -5.12 | 3 |
| control_random | 5018 | 47.6% | 48.9% | -800.28 | -0.159 | +2.93 / -2.96 | 15 |
| fade | 227 | 24.7% | 20.7% | +82.54 | +0.364 | +7.82 / -2.08 | 17 |
| fair_03 | 5657 | 40.4% | 39.6% | +215.29 | +0.038 | +4.73 / -3.14 | 14 |
| fair_10 | 5007 | 38.7% | 35.9% | +1211.08 | +0.242 | +5.26 / -2.93 | 15 |
| fair_fav | 3778 | 69.5% | 66.9% | +810.01 | +0.214 | +3.04 / -6.23 | 6 |
| late_favorite | 1251 | 88.5% | 87.6% | +88.10 | +0.070 | +1.21 / -8.72 | 3 |
| maker_fav | 1092 | 71.7% | 87.2% | -1697.50 | -1.554 | +1.24 / -8.65 | 5 |
| momentum | 951 | 61.6% | 59.7% | +137.06 | +0.144 | +3.87 / -5.84 | 8 |
| pct_scalp | 3053 | 46.3% | n/a | -557.30 | -0.183 | +1.96 / -2.03 | 11 |
| scalp | 411 | 55.7% | n/a | +35.01 | +0.085 | +1.60 / -1.83 | 9 |
| ALL | 26498 | 50.7% | n/a | -497.12 | -0.019 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
