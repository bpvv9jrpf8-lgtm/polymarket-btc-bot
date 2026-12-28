# BTC 5m paper trading report

Updated: 2026-12-28 22:50 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 51 | 51.0% | 52.4% | -9.63 | -0.189 | +4.51 / -5.07 | 3 |
| control_random | 4745 | 47.7% | 48.9% | -762.02 | -0.161 | +2.91 / -2.96 | 15 |
| fade | 213 | 25.8% | 20.6% | +103.93 | +0.488 | +7.82 / -2.07 | 17 |
| fair_03 | 5364 | 40.4% | 39.6% | +216.21 | +0.040 | +4.73 / -3.14 | 14 |
| fair_10 | 4748 | 38.7% | 35.9% | +1175.35 | +0.248 | +5.27 / -2.92 | 15 |
| fair_fav | 3575 | 69.5% | 67.0% | +742.71 | +0.208 | +3.04 / -6.24 | 6 |
| late_favorite | 1196 | 88.9% | 87.6% | +127.68 | +0.107 | +1.21 / -8.72 | 3 |
| maker_fav | 1032 | 71.7% | 87.2% | -1603.60 | -1.554 | +1.24 / -8.65 | 5 |
| momentum | 918 | 61.5% | 59.7% | +123.07 | +0.134 | +3.86 / -5.84 | 8 |
| pct_scalp | 2896 | 46.5% | n/a | -512.40 | -0.177 | +1.96 / -2.04 | 11 |
| scalp | 392 | 55.6% | n/a | +32.24 | +0.082 | +1.59 / -1.81 | 9 |
| ALL | 25130 | 50.8% | n/a | -366.46 | -0.015 | +3.29 / -3.43 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
