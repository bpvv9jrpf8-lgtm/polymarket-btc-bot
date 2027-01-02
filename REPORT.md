# BTC 5m paper trading report

Updated: 2027-01-02 07:15 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 57 | 52.6% | 52.8% | -3.54 | -0.062 | +4.49 / -5.12 | 3 |
| control_random | 5580 | 47.6% | 48.9% | -918.51 | -0.165 | +2.92 / -2.97 | 15 |
| fade | 278 | 23.7% | 20.7% | +76.42 | +0.275 | +7.84 / -2.08 | 17 |
| fair_03 | 6254 | 40.2% | 39.5% | +186.61 | +0.030 | +4.74 / -3.14 | 14 |
| fair_10 | 5556 | 38.5% | 35.8% | +1256.49 | +0.226 | +5.26 / -2.93 | 15 |
| fair_fav | 4180 | 69.3% | 66.8% | +866.04 | +0.207 | +3.05 / -6.22 | 6 |
| late_favorite | 1363 | 88.4% | 87.6% | +84.11 | +0.062 | +1.21 / -8.72 | 3 |
| maker_fav | 1203 | 71.7% | 87.3% | -1867.00 | -1.552 | +1.24 / -8.65 | 5 |
| momentum | 1029 | 62.1% | 59.4% | +229.01 | +0.223 | +3.90 / -5.80 | 8 |
| pct_scalp | 3381 | 46.5% | n/a | -576.83 | -0.171 | +1.96 / -2.02 | 11 |
| scalp | 450 | 56.9% | n/a | +55.49 | +0.123 | +1.58 / -1.80 | 9 |
| ALL | 29331 | 50.6% | n/a | -611.69 | -0.021 | +3.30 / -3.42 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
