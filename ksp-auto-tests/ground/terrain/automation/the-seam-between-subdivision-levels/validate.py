"""Validates the results of "The seam between subdivision levels", from the Markdown of extract.py alone.

    python extract.py reverts-fix.txt reverts-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock, rss-stock    without this mod: the vertices two quads of a seam share are apart already, on Kerbin and on
                        the Earth of Real Solar System
    fix, rss-fix        with this mod as installed: the seam is still open, and wider than without it all along,
                        this mod correcting the finer side only

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod does: the
results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol is
broken. The screenshots are not judged: they show what the figures say. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

INSTALLS = ["stock", "fix", "rss-stock", "rss-fix"]
# The seam is open: the median of the largest gap of a load is at least a third of what the page measured without
# this mod, 157 mm on Kerbin over 7 loads and about 1.3 m on the Earth over 79 (2026-10-04, 2026-11).
OPEN_MM = {"kerbin": 50.0, "earth": 500.0}
# This mod widens it, all along the seam: the median of the mean gap of a load above the one measured without it, 40
# loads each (2026-12-07, Real Solar System 20.2.0.0): 66.8 mm on Kerbin and 0.52 m on the Earth without it, as the
# tables show them, 147.6 mm and 0.85 m with it. Not the largest gap: on the Earth, it lies at the coast at nearly every load, a step of some
# 5.7 m with this mod and without it, which this mod does not change (5.82 m and 5.64 m, the medians).
STOCK_MEAN_MEDIAN_MM = {"kerbin": 66.8, "earth": 520.0}


def length_mm(cell, metres):
    """A length of the tables in millimetres: "1.31 m" or "157.2 mm" (or a bare number in the unit of the body);
    None when the cell holds none."""
    value = ksptest.number((cell or "").split(" ")[0])
    return None if value is None else value * 1000.0 if metres else value


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=INSTALLS)
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = not options.install.endswith("stock")
    body = "earth" if options.install.startswith("rss") else "kerbin"
    metres = body == "earth"
    unit = "m" if metres else "mm"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))
    if fixed:
        checks.check("KSP.log: no correction refused by the safeguard of this mod", log.get("correction refused") == "0",
                     detail=log.get("correction refused", "not read"))
    if body == "earth":
        versions = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}
        checks.check("KSP.log: Real Solar System loaded", versions.get("RealSolarSystem", "not loaded") != "not loaded",
                     detail=versions.get("RealSolarSystem", "not read"))

    rows = tables.get("The loads (%s)" % unit, [[]])[0]
    unread = [r["Load"] for r in rows if length_mm(r["Gap, max"], metres) is None]
    over = (tables.get("Over the loads", [[]]) + [[]])[0]
    loads = ksptest.number(over[0]["Loads"]) if over else None
    checks.check("KSP Diag - Terrain Quads read at every load, the launch included", rows and not unread
                 and loads == len(rows), detail="%d loads, not read: %s" % (len(rows), ", ".join(unread) or "none"))
    settled = [r["load"] for r in tables.get("Loads", [[]])[0] if r["settled after (s)"] == "timeout"]
    checks.check("its reading stops changing at every load", not settled,
                 detail="still changing: %s" % (", ".join(settled) or "none"))
    geometry = (tables.get("Over the loads", [[], []]) + [[], []])[1]
    shared = ksptest.number((geometry[0]["Shared vertices"] if geometry else "").split(" ")[0])
    checks.check("seams found between the highest level and the one below", bool(shared),
                 detail="%s shared vertices" % (geometry[0]["Shared vertices"] if geometry else "none"))
    worth = (over[0]["Worth looking at"] if over else "none")
    checks.check("at least one load worth looking at, its screenshots taken",
                 (ksptest.number(worth.split(" ")[0]) or 0) >= 1, detail=worth)

    median = length_mm(over[0]["Median of the gap max"], metres) if over else None
    checks.check("the seam is open: the median of the largest gap of a load at least %g mm" % OPEN_MM[body],
                 median is not None and median >= OPEN_MM[body], detail="%s mm" % median)
    if fixed:
        mean = length_mm(over[0]["Median of the gap mean"], metres) if over else None
        checks.check("this mod widens the seam: the median of the mean gap of a load above %g mm, measured without it"
                     % STOCK_MEAN_MEDIAN_MM[body], mean is not None and mean > STOCK_MEAN_MEDIAN_MM[body], fix=True,
                     detail="%s mm" % mean)
    checks.exit()


if __name__ == "__main__":
    main()
