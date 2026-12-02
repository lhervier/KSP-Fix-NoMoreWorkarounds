"""Validates the results of "The protocol: a wheel dropped in EVA construction", from the Markdown of
extract-wheel-drop.py alone.

    python extract-wheel-drop.py ../checking/wheel-drop/drops-fix.txt ../checking/wheel-drop/drops-fix.log.gz > out.md
    python validate-wheel-drop.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock       without this mod: the wheel is thrown at every drop
    fix         this mod as installed: the wheel is never thrown

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

DROPS = 5
# Stock throws a wheel set down alone on the Mun, by 0.4 to 2.3 m in the run published: above this, it was thrown.
WHEEL_THROWN_MM = 100
# With this mod, the wheel falls from where it was set down and stays: it goes no higher than this.
FIX_HIGHEST_MM = 10
REST_MAX_S = 150
# What KSP.log says of this mod's fixes, by install: (Terrain installed, LonePartMass installed).
INSTALLED = {"stock": ("0", "0"), "fix": ("1", "1")}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract-wheel-drop.py wrote")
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

    runs = tables.get("Drops", [[]])[0]
    checks.check("%d drops, the wheel set down at each, alone" % DROPS,
                 len(runs) == DROPS and all(r["set down"] == "yes" and r["parts alone"] == "1" for r in runs),
                 detail="; ".join("%s: %s, %s" % (r["drop"], r["set down"], r["parts alone"]) for r in runs))
    slow = [r["drop"] for r in runs if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("the wheel comes to rest at every drop", runs and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))

    wheel = tables.get("The wheel dropped", [[]])[0]
    highest = [ksptest.number(r["Highest (mm)"]) for r in wheel]
    read = [h for h in highest if h is not None]
    detail = "Highest %s mm" % ", ".join(r["Highest (mm)"] for r in wheel)
    checks.check("the wheel is read at every drop", len(wheel) == DROPS and len(read) == DROPS, detail=detail)
    if options.install == "stock":
        checks.check("the wheel is thrown at every drop", read and all(h > WHEEL_THROWN_MM for h in read),
                     detail=detail)
    else:
        checks.check("the wheel is never thrown, it goes no higher than %d mm" % FIX_HIGHEST_MM,
                     read and all(h <= FIX_HIGHEST_MM for h in read), fix=True, detail=detail)
    checks.exit()


if __name__ == "__main__":
    main()
