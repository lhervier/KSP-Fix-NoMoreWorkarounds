"""Validates the results of "Checking the ground: loading the same save", from the Markdown of extract.py alone.

    python extract.py ../../checking/loading/loads-fix.txt ../../checking/loading/loads-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock, rss-stock    without this mod: KSP puts the craft back at the same place, and the ground under it comes
                        back somewhere else at each load
    fix, rss-fix        with this mod as installed: the craft and the ground under it come back at the same place

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

LOADS = 6
# The worlds of each install, as the page names them.
WORLDS = {"stock": terrain.STOCK_WORLDS, "fix": terrain.STOCK_WORLDS,
          "rss-stock": terrain.RSS_WORLDS, "rss-fix": terrain.RSS_WORLDS}
# KSP hands the craft back at the same place at every load: On rails within three micrometres on every series of the
# campaign before, on stock and with the fix.
ON_RAILS_MM = 0.01
# Without this mod the ground under the craft comes back somewhere else at each load, by one or two steps of a float
# at that distance from the centre of the body (0.4 to 1.9 steps over six loads in the campaign before): its spread
# is above a tenth of a step on every world.
STOCK_SPREAD_STEPS = 0.1
# With this mod the ground comes back at the same place: Difference within 0.030 mm on the stock worlds and 0.208 mm
# on the Moon and Earth of Real Solar System (2026-12-03; 0.022 and 0.283 mm in the campaign before).
FIX_SPREAD_MM = {"stock": 0.1, "fix": 0.1, "rss-stock": 0.5, "rss-fix": 0.5}
# What is left of the craft's spread is the craft settling a hair to one side on a collision mesh of flat triangles,
# not the ground: bounded against the step of a float there, as the culprit is (0.03 step at most on 2026-12-03,
# Minmus at 0.112 mm; 0.003 step on the Moon).
FIX_SETTLED_STEPS = 0.1
# A craft at rest within this time, at every load.
REST_MAX_S = 120


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**43.612**" → 43.612; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(WORLDS))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = not options.install.endswith("stock")
    worlds = [terrain.LOADING[w] for w in WORLDS[options.install]]

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))

    rows = tables.get("Loads", [[]])[0]
    loads = len(worlds) * LOADS
    checks.check("%d loads of each of %s, KSP.log saying the same" % (LOADS, ", ".join(worlds)),
                 len(rows) == loads and log.get("initializing flight mode") == str(loads),
                 detail="%d loads read, %s in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    slow = ["%s %s" % (r["series"], r["load"]) for r in rows
            if (ksptest.number(r["rest (s)"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("the craft comes to rest at every load", not slow, detail="not at rest: %s" % (", ".join(slow) or "none"))

    moved = tables.get("Moved (mm)", [[]])[0]
    unread = ["%s %s" % (w, r["load"]) for r in moved for w in worlds if ksptest.number(r.get(w, "").split(" *")[0]) is None]
    checks.check("both instruments recorded at every load", len(moved) == LOADS and not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))

    settled = {r["series"]: r for r in tables.get("Settled", [[]])[0]}
    rails = {w: first(settled.get(w, {}).get("spread of *On rails*")) for w in worlds}
    checks.check("KSP hands the craft back at the same place: On rails within %g mm" % ON_RAILS_MM,
                 all(v is not None and v <= ON_RAILS_MM for v in rails.values()),
                 detail=", ".join("%s %s" % (w, v) for w, v in rails.items()))

    ground = {r["load"]: r for r in tables.get("Difference (mm)", [[]])[0]}
    ground_spread = {w: first(ground.get("**lowest to highest**", {}).get(w)) for w in worlds}
    settled_spread = {w: first(settled.get(w, {}).get("spread of *Settled*")) for w in worlds}
    steps = {w: first(settled.get(w, {}).get("float step there")) for w in worlds}
    moves = [r for r in rows if r["moved by KSP"] != "—"]

    if not fixed:
        low = [w for w in worlds if ground_spread[w] is None or not steps[w]
               or ground_spread[w] < STOCK_SPREAD_STEPS * steps[w]]
        checks.check("the ground comes back somewhere else: Difference spreads over more than %g float step on "
                     "every world" % STOCK_SPREAD_STEPS, not low,
                     detail=", ".join("%s %s mm (step %s)" % (w, ground_spread[w], steps[w]) for w in worlds))
        if options.install == "stock":
            checks.check("KSP moved the craft itself at no load (the rule of the save)", not moves,
                         detail=", ".join("%s %s %s" % (r["series"], r["load"], r["moved by KSP"]) for r in moves)
                         or "none")
    else:
        bound = FIX_SPREAD_MM[options.install]
        checks.check("the craft comes to rest at the same place: Settled within %g float step on every world"
                     % FIX_SETTLED_STEPS,
                     all(settled_spread[w] is not None and steps[w] and settled_spread[w] <= FIX_SETTLED_STEPS * steps[w]
                         for w in worlds), fix=True,
                     detail=", ".join("%s %s mm (step %s)" % (w, settled_spread[w], steps[w]) for w in worlds))
        checks.check("the ground comes back at the same place: Difference within %g mm on every world" % bound,
                     all(v is not None and v <= bound for v in ground_spread.values()), fix=True,
                     detail=", ".join("%s %s mm" % (w, v) for w, v in ground_spread.items()))
        checks.check("KSP moved the craft itself at no load", not moves, fix=True,
                     detail=", ".join("%s %s %s" % (r["series"], r["load"], r["moved by KSP"]) for r in moves)
                     or "none")
    checks.exit()


if __name__ == "__main__":
    main()
