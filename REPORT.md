# BTC 5m paper trading report

Updated: 2026-12-12 13:45 UTC

Paper money only. No real orders.

| Strategy | Trades | Win rate | Break-even | P&L ($) | $ per trade | Avg win / loss | Worst losing streak |
|---|---|---|---|---|---|---|---|
| candles | 18 | 61.1% | 52.9% | +13.80 | +0.767 | +4.42 / -4.98 | 2 |
| control_random | 1742 | 47.0% | 48.5% | -306.71 | -0.176 | +2.85 / -2.86 | 12 |
| fade | 63 | 19.0% | 20.9% | -13.75 | -0.218 | +7.77 / -2.10 | 10 |
| fair_03 | 2189 | 38.7% | 38.3% | +12.18 | +0.006 | +4.87 / -3.07 | 12 |
| fair_10 | 1921 | 37.2% | 34.6% | +436.55 | +0.227 | +5.42 / -2.85 | 15 |
| fair_fav | 1349 | 69.3% | 67.2% | +231.69 | +0.172 | +3.02 / -6.27 | 6 |
| late_favorite | 479 | 91.0% | 87.5% | +158.62 | +0.331 | +1.23 / -8.77 | 3 |
| maker_fav | 387 | 72.1% | 87.3% | -590.10 | -1.525 | +1.23 / -8.64 | 5 |
| momentum | 473 | 61.7% | 59.2% | +99.33 | +0.210 | +3.91 / -5.77 | 6 |
| pct_scalp | 1117 | 46.3% | n/a | -230.56 | -0.206 | +1.97 / -2.08 | 11 |
| scalp | 193 | 54.9% | n/a | +19.07 | +0.099 | +1.60 / -1.73 | 9 |
| ALL | 9931 | 50.0% | n/a | -169.89 | -0.017 | +3.32 / -3.36 | 16 |

**How to read:** a strategy is only interesting if its win rate beats its break-even AND it has 200+ trades. Fewer trades = luck. Scalp: judge by $ per trade (it sells early, so break-even does not apply).

See [BACKTEST.md](BACKTEST.md) for the replay test and scalp settings.

## LIVE (real money)

Trades: 129 | Win rate: 23% | Total P&L: $-8.63

| Day (ET) | P&L |
|---|---|
| 2026-12-01 | -1.33 |
| 2026-12-02 | -7.30 |
