"""Validates the results of "Checking the scatter: loading the same save", from the Markdown of extract.py alone.

    python extract.py ../../checking/loading/loads-fix.txt ../../checking/loading/loads-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the ground comes back elsewhere from one load to the next, and the object followed
            comes back elsewhere against it
    fix     with this mod as installed: the object followed comes back at the same place, on the same ground

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from scatter import ksptest  # noqa: E402

# The series, as the titles of their tables and as the rows of the table of the object followed.
SERIES = {"Kerbin": "Kerbin", "The Mun": "the Mun"}
LOADS = 12
# Without this mod, the ground moves from one load to the next by up to a float step at 600 km (62.5 mm on Kerbin,
# 15.6 mm on the Mun), and the holders are drawn off their quads by a draw of their own: over three loads on
# 2026-12-10, the root point of a tuft of grass on Kerbin moved by 89.5 mm, and its height above the ground by 31 mm.
# A millimetre is far below either: twelve loads drawing less is not a draw, but the fault gone.
STOCK_MM = 1.0
# With this mod, the root point, the ground under it and the gap between them came back within 0.005 mm on Kerbin
# (2026-12-10, three loads). The object is tens of metres from the craft, where single precision resolves a few
# micrometres: half a millimetre leaves room.
FIX_MM = 0.5


def number(cell):
    """The number of a cell: "**89.527**" → 89.527; None when it holds none."""
    return ksptest.number((cell or "").strip("*"))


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
            checks.check("%s: the ground comes back elsewhere, by more than %g mm over the loads" % (series, STOCK_MM),
                         ground is not None and ground > STOCK_MM, detail=detail)
            checks.check("%s: the object comes back elsewhere against the ground, by more than %g mm"
                         % (series, STOCK_MM), above is not None and above > STOCK_MM, detail=detail)
        else:
            checks.check("%s: the root point, the ground under it and the gap between them come back within %g mm"
                         % (series, FIX_MM), None not in (root, ground, above) and max(root, ground, above) <= FIX_MM,
                         fix=True, detail=detail)
    checks.exit()


if __name__ == "__main__":
    main()
