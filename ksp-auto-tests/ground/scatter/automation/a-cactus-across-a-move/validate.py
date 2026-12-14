"""Validates the results of "A cactus across a move of the world" from the Markdown of extract.py alone.

    python extract.py cactus-fix.txt cactus-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in: stock (without this mod) or fix (with it, as installed). A
non-regression test: on stock, a move of the origin of the world moves the ground and the cactus by the same amount,
so the cactus stays where it is against the ground; with this mod, it must stay there too. The same claims hold on
both installs; on stock, the ground must also jump at one move at least, or the run shows nothing. One PASS or FAIL
per claim, exit code 0 when every claim passes. The claim marked (fix) is what this mod promises: the results of a run
on stock, checked with --install fix, fail on that one only; any other failing means the protocol is broken.
Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from scatter import ksptest  # noqa: E402

LOADS = 6
# The game moves the origin once the craft flown is 500 m from it (FloatingOrigin.threshold); run.py stops 496 m from
# it before the move, some 30 m from the cactus. Below 490 m, the stop missed its mark. After the move, the rover is
# a few metres from it.
SHIFT_M, BEFORE_M, AFTER_M = 500.0, 490.0, 10.0
# The object pinned is the cactus the rover drives past: of the kind cactus, near the rover. It passes it 31 to 41 m
# away, depending on how it steered, in the runs of 2026-12-14.
KIND = "cactus"
NEAR_M = 50.0
# Across a move, the cactus stays where it is against the ground. On stock, the ground and the holders of the scatter
# round the same way: in the runs of the driving page (2026-12-10), the object followed by 0.039 mm at most, 4.9 km
# from the rover. Near the origin, single precision steps by hundredths of a millimetre: a tenth leaves room. A holder
# left where stock puts it while the ground is placed in double jumps by centimetres.
ABOVE_MM = 0.1
# On stock, the ground jumps at a move by anything up to a float step at 600 km, 62.5 mm on Kerbin: at least one move
# of six over a millimetre, or the run did not test anything.
STOCK_MM = 1.0
# Between the record after the move and the one as far on again, no move: the cactus does not change.
AGAIN_MM = 0.01


def largest(values):
    """The largest absolute value; None when one is missing."""
    if not values or None in values:
        return None
    return max(abs(v) for v in values)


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
    checks.check("KSP.log: Scatter fix installed %s time(s)" % wanted, log.get("Scatter installed") == wanted,
                 fix=fixed, detail=log.get("Scatter installed", "not read"))
    checks.check("KSP.log: no warning or error of the Scatter fix", log.get("Scatter warnings and errors") == "0",
                 detail=log.get("Scatter warnings and errors", "not read"))

    stops = tables.get("Stops", [[]])[0]
    wrong, mixed = [], []
    for r in stops:
        distance = ksptest.number(r["origin distance (m)"])
        ok = distance is not None and (BEFORE_M <= distance < SHIFT_M if r["stop"] == "before" else distance < AFTER_M)
        if not ok:
            wrong.append("load %s %s (%s m)" % (r["load"], r["stop"], r["origin distance (m)"]))
    for load in sorted({r["load"] for r in stops}):
        names = {r["object recorded"] for r in stops if r["load"] == load}
        if len(names) != 1 or "none" in names:
            mixed.append("load %s: %s" % (load, ", ".join(sorted(names))))
    checks.check("%d loads of three records each" % LOADS, len(stops) == 3 * LOADS, detail="%d records" % len(stops))
    checks.check("each record where the protocol puts it: before under %g m from the origin, from %g m; after and "
                 "again within %g m of it" % (SHIFT_M, BEFORE_M, AFTER_M), not wrong, detail=", ".join(wrong) or "all")
    checks.check("the same object at the three records of a load", not mixed, detail="; ".join(mixed) or "all")

    rows = tables.get("The object followed, across a move of the world", [[]])[0]
    far = []
    for r in rows:
        name = r["the nearest object, pinned"].strip("`")
        distance = ksptest.number(r["from the rover (m)"])
        if " / %s #" % KIND not in name or distance is None or distance > NEAR_M:
            far.append("load %s: %s, %s m" % (r["load"], name, r["from the rover (m)"]))
    checks.check("the object pinned is a %s, within %g m of the rover" % (KIND, NEAR_M), bool(rows) and not far,
                 detail="; ".join(far) or "all")

    def column(name):
        return [ksptest.number(r[name]) for r in rows]

    ground = largest(column("ground under it (mm)"))
    above = largest(column("root point above the ground (mm)"))
    again = largest(column("with no move, largest change (mm)"))
    checks.check("%d moves, each read" % LOADS, len(rows) == LOADS and None not in (ground, above, again),
                 detail="%d moves" % len(rows))
    checks.check("with no move, nothing changes: within %g mm" % AGAIN_MM, again is not None and again <= AGAIN_MM,
                 detail="%s mm at most" % again)
    checks.check("across each move, the cactus stays where it is against the ground, within %g mm" % ABOVE_MM,
                 above is not None and above <= ABOVE_MM, detail="%s mm at most" % above)
    if not fixed:
        checks.check("a move moves the ground: at one move at least, by more than %g mm" % STOCK_MM,
                     ground is not None and ground > STOCK_MM, detail="%s mm at most" % ground)
    checks.exit()


if __name__ == "__main__":
    main()
