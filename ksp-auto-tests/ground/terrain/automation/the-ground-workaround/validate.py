"""Validates the results of "Real Solar System: the ground workaround", from the Markdown of extract.py alone.

    python extract.py reloads-rss-fix.txt reloads-rss-fix.log.gz > out.md
    python validate.py out.md --install rss-fix

--install names the install the run was played in, and so the claims checked:

    rss-stock    without this mod: Real Solar System's workaround runs at every load, and the ground under the craft
                 comes back somewhere else at each load
    rss-fix      with this mod as installed: the workaround still runs at every load, and never moves the craft; the
                 craft and the ground under it come back at the same place

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install rss-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

LOADS = 6
WORLDS = terrain.RSS_WORLDS
INSTALLS = ["rss-stock", "rss-fix"]
# The thresholds of "Checking the ground: loading the same save" on the Moon and Earth (loading/validate.py), the same
# worlds and saves.
ON_RAILS_MM = 0.01
STOCK_SPREAD_STEPS = 0.1
FIX_SPREAD_MM = 0.5
FIX_SETTLED_STEPS = 0.1
REST_MAX_S = 120


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**43.612**" → 43.612; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=INSTALLS)
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "rss-fix"
    worlds = [terrain.LOADING[w] for w in WORLDS]

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))

    rows = tables.get("Loads", [[]])[0]
    loads = len(worlds) * LOADS
    checks.check("%d loads of each of %s, KSP.log saying the same" % (LOADS, ", ".join(worlds)),
                 len(rows) == loads and log.get("initializing flight mode") == str(loads),
                 detail="%d loads read, %s in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    unlanded = ["%s %s %s" % (r["series"], r["load"], r["situation"]) for r in rows if r["situation"] != "LANDED"]
    checks.check("the craft is landed at every load", not unlanded, detail=", ".join(unlanded) or "none")
    checks.check("KSP.log: Real Solar System's workaround ran at every load (%d)" % loads,
                 log.get("Real Solar System's workaround ran") == str(loads),
                 detail=log.get("Real Solar System's workaround ran", "not read"))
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
    moved_detail = ", ".join("%s %s %s" % (r["series"], r["load"], r["moved by KSP"]) for r in moves) or "none"

    if not fixed:
        low = [w for w in worlds if ground_spread[w] is None or not steps[w]
               or ground_spread[w] < STOCK_SPREAD_STEPS * steps[w]]
        checks.check("the ground comes back somewhere else: Difference spreads over more than %g float step on "
                     "every world" % STOCK_SPREAD_STEPS, not low,
                     detail=", ".join("%s %s mm (step %s)" % (w, ground_spread[w], steps[w]) for w in worlds))
    else:
        checks.check("Real Solar System's workaround moved the craft at no load", not moves, fix=True,
                     detail=moved_detail)
        checks.check("the ground comes back at the same place: Difference within %g mm on every world" % FIX_SPREAD_MM,
                     all(v is not None and v <= FIX_SPREAD_MM for v in ground_spread.values()), fix=True,
                     detail=", ".join("%s %s mm" % (w, v) for w, v in ground_spread.items()))
        checks.check("the craft comes to rest at the same place: Settled within %g float step on every world"
                     % FIX_SETTLED_STEPS,
                     all(settled_spread[w] is not None and steps[w] and settled_spread[w] <= FIX_SETTLED_STEPS * steps[w]
                         for w in worlds), fix=True,
                     detail=", ".join("%s %s mm (step %s)" % (w, settled_spread[w], steps[w]) for w in worlds))
        checks.check("KSP.log: this mod placed the terrain of the %d worlds in double precision" % len(worlds),
                     log.get("terrain placed in double precision") == str(len(worlds)), fix=True,
                     detail=log.get("terrain placed in double precision", "not read"))
        checks.check("KSP.log: its safeguard never left a terrain as stock builds it",
                     log.get("correction refused") == "0", fix=True, detail=log.get("correction refused", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
