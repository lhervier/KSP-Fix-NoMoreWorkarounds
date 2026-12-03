"""Validates the results of "Checking the culprit: switching to a craft far away", from the Markdown of extract.py alone.

    python extract.py ../../checking/switching/switches-fix.txt ../../checking/switching/switches-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the ground under the capsule is somewhere else at each loading, the switch does not
            move it, and the capsule comes to rest on it, by as much as it moved
    fix     with this mod as installed: the ground and the capsule are at the same place at each loading

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from terrain import ksptest  # noqa: E402

ROUNDS = 6
# The distances of the game for a landed craft (VesselRanges): packed beyond 350 m, unloaded beyond 2500 m. The
# capsule is 1.97 km from the rover: loaded, packed, and the ] key reaches it.
PACKED_M, UNLOADED_M = 350, 2500
# The game holds a packed craft where the save put it: On rails reads the same height at every line, within a
# thousandth of a millimetre in the campaign before.
ON_RAILS_MM = 0.01
# The switch does not move the ground: from line 1 to line 2 it moved 0.002 mm at most in the campaign before, the
# capsule settling a hair and moving the spot the ray is fired at. A millimetre leaves room for more.
ACROSS_SWITCH_MM = 1.0
# The capsule comes to rest on the ground, by as much as it moved: Moved minus Difference after the switch spread
# over 0.02 mm in the campaign before, on stock as with this mod. A millimetre, as above.
GAP_MM = 1.0
# Without this mod the ground is somewhere else at each loading, by up to about a float step (112.1 mm over the
# series in the campaign before, the step 62.5 mm there): above a tenth of a step.
STOCK_SPREAD_STEPS = 0.1
# With this mod the ground spread over 0.002 mm and the capsule over 0.028 mm (the campaign before): the ground within
# 0.1 mm, the capsule within a tenth of a float step, as on the loading page.
FIX_GROUND_MM = 0.1
FIX_SETTLED_STEPS = 0.1


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["stock", "fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))

    rows = tables.get("Lines", [[]])[0]
    checks.check("%d rounds of two lines" % ROUNDS, len(rows) == ROUNDS * 2, detail="%d lines" % len(rows))
    wrong = []
    for r in rows:
        distance, moved = ksptest.number(r["distance (m)"]), first(r["*Moved*"])
        ok = r["target"] != "none" and distance is not None and PACKED_M < distance < UNLOADED_M and moved is not None
        if r["line"] == "1":
            ok = ok and r["flying"] != r["target"] and moved == 0
        elif r["line"] == "2":
            ok = ok and r["flying"] == r["target"]
        else:
            ok = False
        if not ok:
            wrong.append("round %s line %s (%s m, flying %s, Moved %s)"
                         % (r["round"], r["line"], r["distance (m)"], r["flying"], r["*Moved*"]))
    checks.check("each line recorded where the protocol puts it: the capsule packed, held, then flown",
                 not wrong, detail=", ".join(wrong) or "all")

    series = {r["what"]: r["spread"] for r in tables.get("Over the series", [[]])[0]}
    step = first(series.get("float step there"))
    rails = first(series.get("*On rails*, every line read"))
    checks.check("the capsule is held where the save put it: On rails within %g mm" % ON_RAILS_MM,
                 rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)
    across = first(series.get("*Difference*, across the switch, at most"))
    checks.check("the switch does not move the ground: Difference, line 1 to line 2, within %g mm" % ACROSS_SWITCH_MM,
                 across is not None and across <= ACROSS_SWITCH_MM, detail="%s mm" % across)
    gap = first(series.get("*Moved* minus *Difference*, after the switch"))
    checks.check("the capsule comes to rest by as much as the ground moved: Moved minus Difference within %g mm"
                 % GAP_MM, gap is not None and gap <= GAP_MM, detail="%s mm" % gap)
    settled = first(series.get("*Settled*, after the switch"))
    ground = first(series.get("*Difference*, after the switch"))

    if not fixed:
        checks.check("the ground is somewhere else at each loading: Difference spreads over more than %g float step"
                     % STOCK_SPREAD_STEPS, ground is not None and step and ground > STOCK_SPREAD_STEPS * step,
                     detail="%s mm (step %s mm)" % (ground, step))
    else:
        checks.check("the ground is at the same place at each loading: Difference within %g mm" % FIX_GROUND_MM,
                     ground is not None and ground <= FIX_GROUND_MM, fix=True, detail="%s mm" % ground)
        checks.check("the capsule comes to rest at the same place: Settled within %g float step" % FIX_SETTLED_STEPS,
                     settled is not None and step and settled <= FIX_SETTLED_STEPS * step, fix=True,
                     detail="%s mm (step %s mm)" % (settled, step))
    checks.exit()


if __name__ == "__main__":
    main()
