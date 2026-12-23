# BTC 5m paper trading report

Updated: 2026-12-23 04:30 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 44 | 50.0% | 52.4% | -12.68 | -0.288 | +4.41 / -4.99 | 3 |
| control_random | 3697 | 47.6% | 48.7% | -530.53 | -0.144 | +2.92 / -2.93 | 15 |
| fade | 170 | 25.3% | 20.7% | +73.06 | +0.430 | +7.82 / -2.07 | 17 |
| fair_03 | 4261 | 39.8% | 39.1% | +142.11 | +0.033 | +4.79 / -3.11 | 14 |
| fair_10 | 3773 | 38.1% | 35.3% | +913.92 | +0.242 | +5.35 / -2.90 | 15 |
| fair_fav | 2794 | 69.2% | 67.0% | +496.89 | +0.178 | +3.03 / -6.23 | 6 |
| late_favorite | 939 | 88.6% | 87.6% | +73.24 | +0.078 | +1.21 / -8.69 | 3 |
| maker_fav | 822 | 71.7% | 87.3% | -1284.10 | -1.562 | +1.24 / -8.64 | 5 |
| momentum | 808 | 60.4% | 59.7% | +16.21 | +0.020 | +3.87 / -5.86 | 8 |
| pct_scalp | 2304 | 46.2% | n/a | -452.06 | -0.196 | +1.96 / -2.04 | 11 |
| scalp | 333 | 54.7% | n/a | +14.09 | +0.042 | +1.61 / -1.85 | 9 |
| ALL | 19945 | 50.4% | n/a | -549.85 | -0.028 | +3.31 / -3.41 | 17 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
