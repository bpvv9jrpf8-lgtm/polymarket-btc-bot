#!/usr/bin/env python3
"""
Replay recorded ticks (data/ticks-*.csv) through every strategy, including
scalping with many take-profit / stop-loss settings, and write BACKTEST.md.

To avoid fooling ourselves, scalp settings are CHOSEN on the first half of
the windows and then CHECKED on the second half (which they never saw).

    python backtest.py
"""

import bisect
import csv
import os
import glob
import itertools
from collections import defaultdict
from datetime import datetime

import btc5m_bot as b

OUT = "BACKTEST.md" if b.HORIZON == "5m" else f"BACKTEST_{b.HORIZON}.md"


def load_windows():
    wins = defaultdict(list)
    for path in sorted(glob.glob(os.path.join(b.DATA_DIR, "ticks-*.csv"))):
        with open(path) as f:
            for r in csv.DictReader(f):
                if not r["slug"].startswith("cpc-btc-updown-"):
                    continue
                wins[r["slug"]].append({
                    "ts": datetime.fromisoformat(r["utc"]).timestamp(),
                    "into": float(r["seconds_in"]),
                    "btc": b.num(r["btc"]), "bid": b.num(r["bid"]),
                    "ask": b.num(r["ask"]), "last": b.num(r["last"])})
    # known settlements from the live paper trader
    settled = {}
    try:
        with open(b.TRADES_FILE) as f:
            for r in csv.DictReader(f):
                if r["up_won"] in ("True", "False") and r["method"].startswith("settlement"):
                    settled[r["slug"]] = r["up_won"] == "True"
    except FileNotFoundError:
        pass
    out = []
    for slug, ticks in sorted(wins.items()):
        ticks.sort(key=lambda t: t["ts"])
        if not ticks or ticks[0]["into"] > 15 or ticks[-1]["into"] < b.WINDOW_SEC - 30:
            continue                       # need the whole window
        up = settled.get(slug, infer_outcome(ticks))
        if up is None:
            continue
        out.append({"slug": slug, "ticks": ticks, "up_won": up})
    return out


def infer_outcome(ticks):
    for t in reversed(ticks[-6:]):
        if t["bid"] is not None and t["bid"] >= 0.95:
            return True
        if t["ask"] is not None and t["ask"] <= 0.05:
            return False
        if t["last"] is not None and t["last"] >= 0.95:
            return True
        if t["last"] is not None and t["last"] <= 0.05:
            return False
    return None


def btc_history(all_windows):
    """One continuous (ts, btc) series so candles can span window edges."""
    h = [(t["ts"], t["btc"]) for w in all_windows for t in w["ticks"] if t["btc"]]
    return sorted(h)


def run_hold(windows, strat):
    trades = []
    for w in windows:
        start = next((t["btc"] for t in w["ticks"] if t["btc"]), None)
        for t in w["ticks"]:
            if t["into"] < strat["at_sec"]:
                continue
            if t["into"] > strat["at_sec"] + b.DECIDE_GRACE_SEC:
                break
            ctx = {"btc_start": start, "btc": t["btc"], "bid": t["bid"],
                   "ask": t["ask"], "into": t["into"], "candles": lambda: []}
            sig = strat["fn"](ctx)
            if sig:
                side, px = sig
                won = w["up_won"] == (side == "UP")
                pnl = (b.CONTRACTS if won else 0) - b.CONTRACTS * px - b.fee(px, b.CONTRACTS)
                trades.append({"won": won, "pnl": pnl, "price": px})
                break
    return trades


def run_scalp(windows, hist, P):
    trades = []
    keys = [x[0] for x in hist]
    for w in windows:
        pos = None
        for t in w["ticks"]:
            h = hist[bisect.bisect_right(keys, t["ts"] - 600):
                     bisect.bisect_right(keys, t["ts"])]
            if pos is None:
                sig = b.scalp_entry(h, t["ts"], t["into"], t["bid"], t["ask"], P)
                if sig:
                    pos = {"side": sig[0], "price": sig[1]}
            else:
                ex = b.scalp_exit(pos, t["into"], t["bid"], t["ask"], P)
                if ex:
                    pnl = b.scalp_pnl(pos["price"], ex[0], b.CONTRACTS)
                    trades.append({"won": pnl > 0, "pnl": pnl, "price": pos["price"],
                                   "why": ex[1]})
                    pos = None
                    break
        if pos:   # could not sell -> settles
            won = w["up_won"] == (pos["side"] == "UP")
            pnl = (b.CONTRACTS if won else 0) - b.CONTRACTS * pos["price"] \
                - b.fee(pos["price"], b.CONTRACTS)
            trades.append({"won": won, "pnl": pnl, "price": pos["price"], "why": "held"})
    return trades


def run_fair(windows, hist, P):
    trades = []
    keys = [x[0] for x in hist]
    for w in windows:
        start = next((t["btc"] for t in w["ticks"] if t["btc"]), None)
        for t in w["ticks"]:
            h = hist[bisect.bisect_right(keys, t["ts"] - 700):
                     bisect.bisect_right(keys, t["ts"])]
            fs = b.fair_entry(h, t["ts"], t["into"], start, t["bid"], t["ask"], P)
            if fs:
                side, px, _ = fs
                won = w["up_won"] == (side == "UP")
                pnl = (b.CONTRACTS if won else 0) - b.CONTRACTS * px - b.fee(px, b.CONTRACTS)
                trades.append({"won": won, "pnl": pnl, "price": px})
                break
    return trades


def summary(trades):
    n = len(trades)
    if not n:
        return {"n": 0, "win": 0, "pnl": 0, "per": 0, "be": 0, "aw": 0, "al": 0}
    wins = [t["pnl"] for t in trades if t["pnl"] > 0]
    losses = [t["pnl"] for t in trades if t["pnl"] <= 0]
    return {"n": n, "win": len(wins) / n, "pnl": sum(t["pnl"] for t in trades),
            "per": sum(t["pnl"] for t in trades) / n,
            "be": sum(t["price"] for t in trades) / n,
            "aw": sum(wins) / len(wins) if wins else 0,
            "al": sum(losses) / len(losses) if losses else 0}


def row(name, s):
    return (f"| {name} | {s['n']} | {s['win']:.0%} | {s['pnl']:+.2f} | "
            f"{s['per']:+.3f} | {s['aw']:+.2f} / {s['al']:+.2f} |")


def main():
    windows = load_windows()
    hist = btc_history(windows)
    half = len(windows) // 2
    train, test = windows[:half], windows[half:]
    hrs = len(windows) * b.WINDOW_SEC / 3600
    L = [f"# Backtest on recorded data", "",
         f"Windows with full data: **{len(windows)}** (~{hrs:.1f} hours of trading). "
         f"Size {b.CONTRACTS} contracts per trade. Fees included.", "",
         "| Strategy | Trades | Win % | P&L ($) | $ per trade | Avg win / avg loss |",
         "|---|---|---|---|---|---|"]
    for s in b.STRATEGIES:
        if s["name"] == "candles":
            continue        # needs exchange candles; tested live only
        L.append(row(s["name"], summary(run_hold(windows, s))))
    L.append(row("scalp (default settings)", summary(run_scalp(windows, hist, b.SCALP))))
    L.append(row("fair_value (default)", summary(run_fair(windows, hist, b.FAIR))))
    L += ["", "## Fair value: required edge, first half vs second half", "",
          "| Edge | Start s | Train trades | Train win % | Train $/trade | "
          "Test trades | Test win % | Test $/trade |", "|---|---|---|---|---|---|---|---|"]
    for edge, st in itertools.product([0.0, 0.03, 0.06, 0.10, 0.15], [30, 60, 120]):
        P = dict(b.FAIR, edge=edge, start=st)
        tr, te = summary(run_fair(train, hist, P)), summary(run_fair(test, hist, P))
        L.append(f"| {edge:.2f} | {st} | {tr['n']} | {tr['win']:.0%} | {tr['per']:+.3f} | "
                 f"{te['n']} | {te['win']:.0%} | {te['per']:+.3f} |")

    # --- scalp settings search on TRAIN, checked on TEST
    grid = {"tp": [0.04, 0.06, 0.08, 0.12], "sl": [0.03, 0.05, 0.08, 0.15],
            "candles": [1, 2, 3], "min_move": [0.0, 0.01, 0.02, 0.04],
            "max_px": [0.70, 0.85]}
    results = []
    for tp, sl, c, mm, mx in itertools.product(*grid.values()):
        P = dict(b.SCALP, tp=tp, sl=sl, candles=c, min_move=mm, max_px=mx)
        tr = summary(run_scalp(train, hist, P))
        if tr["n"] >= 8:
            results.append((tr["per"], P, tr))
    results.sort(key=lambda x: x[0], reverse=True)
    L += ["", "## Scalp: best settings on first half, checked on second half", "",
          f"Train = first {len(train)} windows, Test = last {len(test)} windows.", "",
          "| TP | SL | Candles | Min move % | Max px | Train trades | Train $/trade | "
          "Test trades | Test win % | Test $/trade |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for per, P, tr in results[:8]:
        te = summary(run_scalp(test, hist, P))
        L.append(f"| {P['tp']:.2f} | {P['sl']:.2f} | {P['candles']} | {P['min_move']} | {P['max_px']} | "
                 f"{tr['n']} | {tr['per']:+.3f} | {te['n']} | {te['win']:.0%} | "
                 f"{te['per']:+.3f} |")
    L += ["", "**Rule:** trust a setting only if it is positive on BOTH halves "
          "with lots of trades. Few trades = luck."]
    text = "\n".join(L) + "\n"
    open(OUT, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
