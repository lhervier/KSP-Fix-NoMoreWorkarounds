"""Validates the results of "Checking the scatter: under BurstPQS" (driving on while the world moves), from the Markdown
of extract.py alone.

    python extract.py ../../checking/burst-pqs/moves-burstpqs-fix.txt ../../checking/burst-pqs/moves-burstpqs-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-fix

--install names the install the run was played in, and so the claims checked:

    burstpqs-stock    BurstPQS without this mod: a move of the origin of the world moves the object followed against
                      the ground
    burstpqs-fix      with this mod as installed: a move of the origin moves neither

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install burstpqs-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402
from scatter import ksptest  # noqa: E402

LOADS = 6
# The game moves the origin once the craft flown is 500 m from it (FloatingOrigin.threshold); run.py stops 498 m from
# it before the move. Below 490 m, the stop missed its mark. After the move, the rover is a few metres from it.
SHIFT_M, BEFORE_M, AFTER_M = 500.0, 490.0, 10.0
# No claim on the ground with BurstPQS alone: KSP Diag - Scatter reads the ground under the root point of the object,
# and when that point jumps, the ground read under it moves with the slope (by up to 5.0 mm, run of 2026-12-14), though
# BurstPQS holds the ground itself (the terrain campaigns of BurstPQS).
# BurstPQS alone leaves the holders where stock hangs them, and a move draws them again by a draw of their own: the
# vertices of the scatter jumped by −31.5 to +23.7 mm (BurstPQS 1.0.30). At least one move of six over a millimetre.
STOCK_MM = 1.0
# With this mod, as on the driving page: neither the ground nor the object moves, within 0.1 mm.
FIX_MM = 0.1
# Between the record after the move and the one as far on again, no move: the object does not change.
AGAIN_MM = 0.01


def largest(values):
    """The largest absolute value; None when one is missing."""
    if not values or None in values:
        return None
    return max(abs(v) for v in values)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["burstpqs-stock", "burstpqs-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "burstpqs-fix"
    scatter.check_burstpqs(checks, tables, ["Kerbin"], fixed)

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

    def column(name):
        return [ksptest.number(r[name]) for r in rows]

    root = largest(column("root point (mm)"))
    ground = largest(column("ground under it (mm)"))
    above = largest(column("root point above the ground (mm)"))
    again = largest(column("with no move, largest change (mm)"))
    checks.check("%d moves, each read" % LOADS, len(rows) == LOADS and None not in (root, ground, above, again),
                 detail="%d moves" % len(rows))
    checks.check("with no move, nothing changes: within %g mm" % AGAIN_MM, again is not None and again <= AGAIN_MM,
                 detail="%s mm at most" % again)
    if not fixed:
        checks.check("a move moves the object against the ground: at one move at least, by more than %g mm"
                     % STOCK_MM, above is not None and above > STOCK_MM, detail="%s mm at most" % above)
    else:
        checks.check("no move moves the ground, the object, nor the object against the ground: within %g mm" % FIX_MM,
                     None not in (ground, root, above) and max(ground, root, above) <= FIX_MM, fix=True,
                     detail="ground %s mm, root %s mm, above the ground %s mm at most" % (ground, root, above))
    checks.exit()


if __name__ == "__main__":
    main()
