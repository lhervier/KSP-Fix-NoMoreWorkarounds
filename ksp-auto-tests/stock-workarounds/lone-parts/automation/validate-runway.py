"""Validates the results of "Checking parts lying alone: on the runway", from the Markdown of extract-loads.py alone.

    python extract-loads.py ../checking/runway/loads-fix.txt ../checking/runway/loads-fix.log.gz > out.md
    python validate-runway.py out.md --install fix

--install names the install the run was played in, and so the claims checked; both load lone-parts-runway:

    stock       without this mod: the wheels go up at every load
    fix         this mod as installed: the wheels and the batteries never go up, the panels end where they start

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

LOADS = 10
WHEELS = ["wheel 1", "wheel 2"]
BATTERIES = ["battery 1", "battery 2"]
PANELS = ["panel 1", "panel 2"]
# Stock throws the wheels at every load on the runway, 0.2 to 15.6 m up in the run published: above this, it threw
# them.
WHEEL_THROWN_MM = 100
# With this mod, a wheel or a battery goes no higher than this.
FIX_HIGHEST_MM = 10
# With this mod, the runway comes back where it was: a panel ends within this of where it starts. On stock, the
# runway comes back at another height, and the panels with it.
FIX_PANEL_MOVED_MM = 5
REST_MAX_S = 150
# What KSP.log says of this mod's fixes, by install: (Terrain installed, LonePartMass installed).
INSTALLED = {"stock": ("0", "0"), "fix": ("1", "1")}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract-loads.py wrote")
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
    read = [row for row in highest if all(ksptest.number(row.get(p)) is not None for p in loneparts.RUNWAY_PARTS)]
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
        checks.check("the wheels go up at every load", wheels and all(w is not None and w > WHEEL_THROWN_MM
                                                                     for w in wheels),
                     detail="Highest " + span(wheels))
    else:
        checks.check("the wheels never go up", wheels and all(w is not None and w <= FIX_HIGHEST_MM for w in wheels),
                     fix=True, detail="Highest " + span(wheels))
        batteries = values(highest, BATTERIES)
        checks.check("the batteries never go up", all(b is not None and b <= FIX_HIGHEST_MM for b in batteries),
                     fix=True, detail="Highest " + span(batteries))
        panels = values(moved, PANELS)
        checks.check("the panels end within %d mm of where they start" % FIX_PANEL_MOVED_MM,
                     all(p is not None and abs(p) <= FIX_PANEL_MOVED_MM for p in panels), fix=True,
                     detail="Moved " + span(panels))
    checks.exit()


if __name__ == "__main__":
    main()
