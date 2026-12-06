"""Validates the results of "Kerbal Planetary Base Systems: a base on the ground", the save made again with this mod,
from the Markdown of extract-base-save-again.py alone.

    python extract-base-save-again.py base-save-again.txt base-save-again.log.gz > out.md
    python validate-base-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the base of 28 parts at
rest on this mod's ground, Kerbal Planetary Base Systems and this mod both running. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

PARTS = 28
REST_MAX_S = 120
# Made on stock, the base lies about 35 mm inside the ground of this mod, and comes to rest about that much higher
# (2026-12-06): it follows the ground. A base thrown by its loading would go far beyond.
MOVED_MAX_MM = 100


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Terrain fix installed once", log.get("Terrain installed") == "1",
                 detail=log.get("Terrain installed", "not read"))
    checks.check("KSP.log: this mod placed the terrain of Kerbin in double precision",
                 log.get("terrain placed in double precision") == "1",
                 detail=log.get("terrain placed in double precision", "not read"))
    version = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}.get(
        "PlanetarySurfaceStructures", "not read")
    checks.check("KSP.log: Kerbal Planetary Base Systems loaded", version not in ("not read", "not loaded"),
                 detail=version)
    checks.check("KSP moved the base itself at no load", log.get("Moving Vessel") == "0",
                 detail=log.get("Moving Vessel", "not read"))

    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("the base comes to rest", seconds is not None and seconds <= REST_MAX_S, detail="%s s" % seconds)

    row = (tables.get("Saved again with this mod", [[]])[0] or [{}])[0]
    moved = ksptest.number(row.get("*Moved*"))
    checks.check("the base follows the ground, not thrown: Moved within %d mm" % MOVED_MAX_MM,
                 moved is not None and abs(moved) <= MOVED_MAX_MM, detail="%s mm" % row.get("*Moved*"))

    vessels = tables.get("The save on the disk", [[]])[0]
    checks.check("the save holds the base, landed, its %d parts" % PARTS,
                 any(v["situation"] == "LANDED" and v["parts"] == str(PARTS) for v in vessels),
                 detail=", ".join("%s %s %s parts" % (v["vessel"], v["situation"], v["parts"]) for v in vessels)
                 or "no landed vessel")
    checks.exit()


if __name__ == "__main__":
    main()
