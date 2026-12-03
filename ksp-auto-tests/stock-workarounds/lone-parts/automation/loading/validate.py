"""Validates the results of "Checking parts lying alone: loading the same save", from the Markdown of
extract.py alone.

    python extract.py ../../checking/loading/loads-fix.txt ../../checking/loading/loads-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock       without this mod, lone-parts-loading-set-down: the wheels are thrown at every load
    fix         this mod as installed, lone-parts-loading-save-again: no part goes up, every part ends where it was

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from loneparts import ksptest  # noqa: E402
import loneparts  # noqa: E402

LOADS = 10
WHEELS = ["wheel 1", "wheel 2"]
# Stock throws a wheel lying alone on its tyre by metres at every load on the Mun (1.2 to 5.9 m, and 1.3 to 13.7 m
# in the campaign before): above this, it was thrown.
WHEEL_THROWN_MM = 500
# With this mod, the ground comes back where it was: a part goes up a millimetre or two at most (the batteries) and
# ends within a few tenths of a millimetre of where it starts.
FIX_HIGHEST_MM = 10
FIX_MOVED_MM = 5
REST_MAX_S = 150
# What KSP.log says of this mod's fixes, by install: (Terrain installed, LonePartMass installed).
INSTALLED = {"stock": ("0", "0"), "fix": ("1", "1")}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLED))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    terrain, lone = INSTALLED[options.install]
    checks.check("KSP.log: Terrain fix installed %s time(s)" % terrain, log.get("Terrain installed") == terrain,
                 fix=terrain == "1", detail=log.get("Terrain installed", "not read"))
    checks.check("KSP.log: Lone part mass fix installed %s time(s)" % lone, log.get("LonePartMass installed") == lone,
                 fix=lone == "1", detail=log.get("LonePartMass installed", "not read"))

    highest = tables.get("Highest (mm)", [[]])[0]
    moved = tables.get("Moved (mm)", [[]])[0]
    read = [row for row in highest if all(ksptest.number(row.get(p)) is not None for p in loneparts.PARTS)]
    checks.check("%d loads, the six parts read at each" % LOADS, len(highest) == LOADS and len(read) == LOADS,
                 detail="%d loads, %d read in full" % (len(highest), len(read)))
    rest = tables.get("Rest", [[]])[0]
    slow = [row["load"] for row in rest if (ksptest.number(row["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("the parts come to rest at every load", len(rest) == LOADS and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))

    def values(table, parts):
        return [ksptest.number(row.get(p)) for row in table for p in parts]

    def span(numbers):
        numbers = [n for n in numbers if n is not None]
        return "%+.1f to %+.1f mm" % (min(numbers), max(numbers)) if numbers else "none"

    wheels = values(highest, WHEELS)
    if options.install == "stock":
        checks.check("the wheels are thrown at every load", wheels and all(w is not None and w > WHEEL_THROWN_MM
                                                                          for w in wheels),
                     detail="Highest " + span(wheels))
    else:
        checks.check("the wheels are not thrown, at any load", wheels and all(w is not None and w < WHEEL_THROWN_MM
                                                                             for w in wheels),
                     fix=True, detail="Highest " + span(wheels))
        rises = values(highest, loneparts.PARTS)
        checks.check("no part goes up more than %d mm" % FIX_HIGHEST_MM,
                     all(r is not None and r <= FIX_HIGHEST_MM for r in rises), fix=True,
                     detail="Highest " + span(rises))
        ends = values(moved, loneparts.PARTS)
        checks.check("every part ends within %d mm of where it starts" % FIX_MOVED_MM,
                     all(m is not None and abs(m) <= FIX_MOVED_MM for m in ends), fix=True,
                     detail="Moved " + span(ends))
    checks.exit()


if __name__ == "__main__":
    main()
