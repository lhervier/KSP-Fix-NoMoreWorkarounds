"""Validates the results of "Checking the scatter: under BurstPQS" (loading the same save), from the Markdown of
extract.py alone.

    python extract.py ../../checking/burst-pqs/loads-burstpqs-fix.txt ../../checking/burst-pqs/loads-burstpqs-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-fix

--install names the install the run was played in, and so the claims checked:

    burstpqs-stock    BurstPQS without this mod: it builds Kerbin and the Mun, and the object followed comes back
                      elsewhere against the ground
    burstpqs-fix      with this mod as installed: the object followed comes back at the same place, on the same ground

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

# The series, as the titles of their tables and as the rows of the table of the object followed.
SERIES = {"Kerbin": "Kerbin", "The Mun": "the Mun"}
LOADS = 12
# No claim on the ground alone: KSP Diag - Scatter reads the ground under the root point of the object, and with BurstPQS
# alone that point moves, the ground read under it with the slope (1.019 mm on Kerbin for a root point 140.9 mm apart,
# run of 2026-12-14), though BurstPQS holds the ground itself (the terrain campaigns of BurstPQS).
# BurstPQS alone leaves the holders where stock hangs them, drawn off their quads by a draw of their own: the
# vertices of the scatter came back by a median 190 mm on Kerbin, 25 mm on the Mun (BurstPQS 1.0.30). A millimetre is
# far below either: twelve loads drawing less is not a draw, but the fault gone.
STOCK_MM = 1.0
# With this mod, as on the loading page: the root point, the ground under it and the gap between them within half a
# millimetre.
FIX_MM = 0.5


def number(cell):
    """The number of a cell: "**89.527**" → 89.527; None when it holds none."""
    return ksptest.number((cell or "").strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["burstpqs-stock", "burstpqs-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "burstpqs-fix"
    scatter.check_burstpqs(checks, tables, ["Kerbin", "Mun"], fixed)

    loads = {r["series"]: (r["loads"], r["lines recorded"]) for r in tables.get("Loads", [[]])[0]}
    checks.check("%d loads of each save, Kerbin then the Mun, a line recorded after each" % LOADS,
                 list(loads) == ["kerbin", "mun"] and all(v == (str(LOADS), str(LOADS)) for v in loads.values()),
                 detail=", ".join("%s: %s loads, %s lines" % (k, v[0], v[1]) for k, v in loads.items()) or "none")
    followed = {r["series"]: r for r in tables.get("The object followed", [[]])[0]}
    for title, series in SERIES.items():
        name = followed.get(series, {}).get("the nearest object, pinned at every load", "")
        checks.check("%s: the same nearest object at every load" % series, name.count("`") == 2, detail=name or "none")
        rows = tables.get(title, [[]])[0]
        last = rows[-1] if rows else {}
        root = number(last.get("root point, from the centre of the body (mm)"))
        ground = number(last.get("ground under it, from the centre of the body (mm)"))
        above = number(last.get("root point above the ground (mm)"))
        detail = "ranges: root %s mm, ground %s mm, above the ground %s mm" % (root, ground, above)
        if not fixed:
            checks.check("%s: the object comes back elsewhere against the ground, by more than %g mm"
                         % (series, STOCK_MM), above is not None and above > STOCK_MM, detail=detail)
        else:
            checks.check("%s: the root point, the ground under it and the gap between them come back within %g mm"
                         % (series, FIX_MM), None not in (root, ground, above) and max(root, ground, above) <= FIX_MM,
                         fix=True, detail=detail)
    checks.exit()


if __name__ == "__main__":
    main()
