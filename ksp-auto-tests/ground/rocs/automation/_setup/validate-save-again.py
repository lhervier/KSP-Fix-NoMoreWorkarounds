"""Validates rocs-loading-save-again, the save of "Checking the ROCs: loading the same save" made again with this mod,
from the Markdown of extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the kerbal still on its
stone and the pod both at rest and landed, the fixes of the ground and of the surface features running, nothing of
this mod left in the save. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import rocs  # noqa: E402
from rocs import ksptest  # noqa: E402

REST_MAX_S = 120
# Made without the fix of the surface features, the stone stands 9.4 mm lower with it, and the kerbal comes to rest
# that much lower (9.4 mm at every load in the campaign before). A kerbal that slid off its stone, or was
# thrown, would go far beyond.
MOVED_MAX_MM = 50
# The two landed craft of the save: Jebediah Kerman, and the pod Jebediah stepped out of; one part each.
CRAFT, PARTS = 2, 1


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Terrain fix installed once", log.get("Terrain installed") == "1",
                 detail=log.get("Terrain installed", "not read"))
    checks.check("KSP.log: Surface features fix installed once", log.get("Rocs installed") == "1",
                 detail=log.get("Rocs installed", "not read"))
    checks.check("KSP.log: this mod drew the surface features of the Mun from their quads",
                 log.get("features drawn from their quads") not in (None, "0"),
                 detail=log.get("features drawn from their quads", "not read"))
    checks.check("KSP.log: every holder hung from its quad", log.get("holder not hung") == "0",
                 detail=log.get("holder not hung", "not read"))
    checks.check("KSP moved no craft itself", log.get("Moving Vessel") == "0",
                 detail=log.get("Moving Vessel", "not read"))

    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("both craft come to rest", seconds is not None and seconds <= REST_MAX_S
                 and rest[0]["craft read"] == str(CRAFT),
                 detail="%s s, %s craft" % (seconds, rest[0]["craft read"] if rest else "no"))

    row = (tables.get("Saved again with this mod", [[]])[0] or [{}])[0]
    moved = ksptest.number(row.get("*Moved*"))
    checks.check("the kerbal stays on its stone, not thrown: Moved within %d mm" % MOVED_MAX_MM,
                 moved is not None and abs(moved) <= MOVED_MAX_MM, detail="%s mm" % row.get("*Moved*"))

    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))

    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["situation"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["situation"], v["parts"]) for v in vessels if v["save"] == "started from")
    checks.check("the save holds the kerbal and the pod, landed, as the save it started from",
                 len(after) == CRAFT and after == before and all(s == "LANDED" and p == str(PARTS) for _, s, p in after),
                 detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
