"""Validates the results of "Kopernicus: a landed craft reloaded in flight", from the Markdown of extract.py alone.

    python extract.py reloads-kopernicus-fix.txt reloads-kopernicus-fix.log.gz > out.md
    python validate.py out.md --install kopernicus-fix

--install names the install the run was played in, and so the claims checked:

    kopernicus-stock    without this mod, under Kopernicus 252 or later: KSP puts the craft back at the same place,
                        and the ground under it comes back somewhere else at each load, as without Kopernicus
    kopernicus-fix      with this mod as installed: the craft and the ground under it come back at the same place, the
                        craft does not rise as the flight loads, and this mod places the terrain of every world

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install kopernicus-fix, fail on those only; any other failing means
the protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

LOADS = 6
WORLDS = terrain.STOCK_WORLDS
INSTALLS = ["kopernicus-stock", "kopernicus-fix"]
# The thresholds of "Checking the ground: loading the same save" on the stock worlds (loading/validate.py), the same
# worlds and saves.
ON_RAILS_MM = 0.01
STOCK_SPREAD_STEPS = 0.1
FIX_SPREAD_MM = 0.1
FIX_SETTLED_STEPS = 0.1
REST_MAX_S = 120
# A craft thrown up as the flight loads rises by metres (1.24 m on Kerbin without this fix, under Kopernicus 252, on
# 2026-11-04); with it, it rose by 0.175 mm at most, on Gilly without Kopernicus (loading, 2026-12-03): what is left
# is the craft settling, not a jump.
FIX_HIGHEST_MM = 1.0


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
    fixed = options.install == "kopernicus-fix"
    worlds = [terrain.LOADING[w] for w in WORLDS]

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    # The latest Kopernicus CKAN offers, as long as it places the origin from the orbit of a landed craft too.
    version = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}.get("Kopernicus", "not read")
    release = version.split(".")[-1]
    checks.check("KSP.log: Kopernicus release 252 or later loaded", release.isdigit() and int(release) >= 252,
                 detail=version)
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
    highest = {r["load"]: r for r in tables.get("Highest (mm)", [[]])[0]}
    most = {w: first(highest.get("**most**", {}).get(w)) for w in worlds}
    moves = [r for r in rows if r["moved by KSP"] != "—"]

    if not fixed:
        low = [w for w in worlds if ground_spread[w] is None or not steps[w]
               or ground_spread[w] < STOCK_SPREAD_STEPS * steps[w]]
        checks.check("the ground comes back somewhere else: Difference spreads over more than %g float step on "
                     "every world" % STOCK_SPREAD_STEPS, not low,
                     detail=", ".join("%s %s mm (step %s)" % (w, ground_spread[w], steps[w]) for w in worlds))
    else:
        checks.check("the craft comes to rest at the same place: Settled within %g float step on every world"
                     % FIX_SETTLED_STEPS,
                     all(settled_spread[w] is not None and steps[w] and settled_spread[w] <= FIX_SETTLED_STEPS * steps[w]
                         for w in worlds), fix=True,
                     detail=", ".join("%s %s mm (step %s)" % (w, settled_spread[w], steps[w]) for w in worlds))
        checks.check("the ground comes back at the same place: Difference within %g mm on every world" % FIX_SPREAD_MM,
                     all(v is not None and v <= FIX_SPREAD_MM for v in ground_spread.values()), fix=True,
                     detail=", ".join("%s %s mm" % (w, v) for w, v in ground_spread.items()))
        checks.check("the craft does not rise as the flight loads: Highest within %g mm on every world"
                     % FIX_HIGHEST_MM,
                     all(v is not None and v <= FIX_HIGHEST_MM for v in most.values()), fix=True,
                     detail=", ".join("%s %s mm" % (w, v) for w, v in most.items()))
        checks.check("KSP moved the craft itself at no load", not moves, fix=True,
                     detail=", ".join("%s %s %s" % (r["series"], r["load"], r["moved by KSP"]) for r in moves)
                     or "none")
        checks.check("KSP.log: this mod placed the terrain of the %d worlds in double precision" % len(worlds),
                     log.get("terrain placed in double precision") == str(len(worlds)), fix=True,
                     detail=log.get("terrain placed in double precision", "not read"))
        checks.check("KSP.log: its safeguard never left a terrain as stock builds it",
                     log.get("correction refused") == "0", fix=True, detail=log.get("correction refused", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
