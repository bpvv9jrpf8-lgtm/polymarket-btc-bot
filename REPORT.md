# BTC 5m paper trading report

Updated: 2026-12-16 11:35 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 25 | 56.0% | 51.8% | +9.25 | +0.370 | +4.49 / -4.88 | 2 |
| control_random | 2366 | 47.4% | 48.9% | -427.96 | -0.181 | +2.87 / -2.93 | 15 |
| fade | 94 | 26.6% | 21.2% | +47.15 | +0.502 | +7.78 / -2.14 | 10 |
| fair_03 | 2852 | 38.7% | 38.7% | -120.33 | -0.042 | +4.82 / -3.11 | 12 |
| fair_10 | 2508 | 36.7% | 35.0% | +311.82 | +0.124 | +5.37 / -2.91 | 15 |
| fair_fav | 1799 | 68.8% | 67.0% | +238.32 | +0.132 | +3.03 / -6.24 | 6 |
| late_favorite | 618 | 89.3% | 87.6% | +90.24 | +0.146 | +1.21 / -8.73 | 3 |
| maker_fav | 521 | 71.6% | 87.4% | -821.60 | -1.577 | +1.24 / -8.67 | 5 |
| momentum | 555 | 61.1% | 59.3% | +69.38 | +0.125 | +3.90 / -5.80 | 8 |
| pct_scalp | 1486 | 46.4% | n/a | -290.31 | -0.195 | +1.96 / -2.06 | 11 |
| scalp | 233 | 54.9% | n/a | +12.87 | +0.055 | +1.58 / -1.80 | 9 |
| ALL | 13057 | 49.8% | n/a | -881.16 | -0.067 | +3.30 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
