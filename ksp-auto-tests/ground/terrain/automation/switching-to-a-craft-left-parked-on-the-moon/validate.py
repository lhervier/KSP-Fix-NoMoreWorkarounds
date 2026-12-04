"""Validates the results of "Real Solar System: switching to a craft left parked, on the Moon", from the Markdown of
extract.py alone.

    python extract.py switches-rss-fix.txt switches-rss-fix.log.gz > out.md
    python validate.py out.md --install rss-fix

--install names the install the run was played in, and so the claims checked:

    rss-stock    without this mod: the ground under the capsule is built somewhere else at each switch
    rss-fix      with this mod as installed: the ground and the capsule are at the same place at each switch, the
                 capsule resting by as much as the ground moved, and Real Solar System's ground workaround, which runs
                 at the switch, moves nothing

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install rss-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from terrain import ksptest  # noqa: E402

ROUNDS = 6
# The distance of the game beyond which a landed craft is not loaded (VesselRanges), the same under Real Solar System.
# The capsule lies about 3 km from the rover: not loaded as the save opens, switched to from the map view.
UNLOADED_M = 2500
# The thresholds of "Checking the culprit: switching to a craft far away" (switching/validate.py), the ground with
# this mod within 0.5 mm as on the Moon and Earth of the loading page, the step of a float 125 mm there. The save was
# made with this mod: without it, the ground is often built above the capsule, which is flung up to metres high and
# may come to rest otherwise, so that the capsule resting by as much as the ground moved is checked with it alone.
ON_RAILS_MM = 0.01
GAP_MM = 1.0
STOCK_SPREAD_STEPS = 0.1
FIX_GROUND_MM = 0.5
FIX_SETTLED_STEPS = 0.1


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["rss-stock", "rss-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "rss-fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))
    # Once as the save is loaded, for the rover, and once at the switch, for the capsule.
    ran = ksptest.number(log.get("Real Solar System's workaround ran"))
    checks.check("KSP.log: Real Solar System's workaround ran at every load and every switch",
                 ran is not None and ran >= 2 * ROUNDS, detail=log.get("Real Solar System's workaround ran", "not read"))

    rows = tables.get("Lines", [[]])[0]
    checks.check("%d rounds of two lines" % ROUNDS, len(rows) == ROUNDS * 2, detail="%d lines" % len(rows))
    wrong = []
    for r in rows:
        distance, moved = ksptest.number(r["distance (m)"]), first(r["*Moved*"])
        ok = r["target"] != "none" and distance is not None and distance > UNLOADED_M
        if r["line"] == "1":
            ok = ok and r["flying"] != r["target"] and moved is None
        elif r["line"] == "2":
            ok = ok and r["flying"] == r["target"] and moved is not None
        else:
            ok = False
        if not ok:
            wrong.append("round %s line %s (%s m, flying %s, Moved %s)"
                         % (r["round"], r["line"], r["distance (m)"], r["flying"], r["*Moved*"]))
    checks.check("each line recorded where the protocol puts it: the capsule not loaded, then flown",
                 not wrong, detail=", ".join(wrong) or "all")

    series = {r["what"]: r["spread"] for r in tables.get("Over the series", [[]])[0]}
    step = first(series.get("float step there"))
    rails = first(series.get("*On rails*, every line read"))
    checks.check("the capsule is handed back where the save put it: On rails within %g mm" % ON_RAILS_MM,
                 rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)
    settled = first(series.get("*Settled*, after the switch"))
    ground = first(series.get("*Difference*, after the switch"))

    if not fixed:
        checks.check("the ground is somewhere else at each switch: Difference spreads over more than %g float step"
                     % STOCK_SPREAD_STEPS, ground is not None and step and ground > STOCK_SPREAD_STEPS * step,
                     detail="%s mm (step %s mm)" % (ground, step))
    else:
        checks.check("the ground is at the same place at each switch: Difference within %g mm" % FIX_GROUND_MM,
                     ground is not None and ground <= FIX_GROUND_MM, fix=True, detail="%s mm" % ground)
        gap = first(series.get("*Moved* minus *Difference*, after the switch"))
        checks.check("the capsule comes to rest by as much as the ground moved: Moved minus Difference within %g mm"
                     % GAP_MM, gap is not None and gap <= GAP_MM, fix=True, detail="%s mm" % gap)
        checks.check("the capsule comes to rest at the same place: Settled within %g float step" % FIX_SETTLED_STEPS,
                     settled is not None and step and settled <= FIX_SETTLED_STEPS * step, fix=True,
                     detail="%s mm (step %s mm)" % (settled, step))
        checks.check("KSP.log: nothing moved a craft onto the ground", log.get("Moving Vessel") == "0", fix=True,
                     detail=log.get("Moving Vessel", "not read"))
        placed = ksptest.number(log.get("terrain placed in double precision"))
        checks.check("KSP.log: this mod placed the terrain of the Moon in double precision",
                     placed is not None and placed >= 1, fix=True,
                     detail=log.get("terrain placed in double precision", "not read"))
        checks.check("KSP.log: its safeguard never left a terrain as stock builds it",
                     log.get("correction refused") == "0", fix=True, detail=log.get("correction refused", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
