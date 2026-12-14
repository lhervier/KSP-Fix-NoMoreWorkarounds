"""Validates a save of "Checking Construction Ground" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the base, Bill and the pod
at rest and landed, the anchor near where the save put it (the save made on stock is put back on the ground once),
this mod running, nothing of it left in the save. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionground  # noqa: E402
from constructionground import ksptest  # noqa: E402

REST_MAX_S = 120
# The save made by hand was made on stock, where the collider of the anchor stops 20.8 mm above its bottom; this mod
# brings it down to the bottom, and KSP puts the base back on the ground once, at this first load with this mod: up by
# 19.1 mm (2026-12-14), "ground contact! - error. Moving Vessel" once in KSP.log. Saved again, the base no longer moves.
# An anchor thrown, or lifted by anything else, would go beyond.
MOVED_MAX_MM = 25
MOVES_MAX = 1


def main():
    tables = constructionground.read_markdown(sys.argv[1])
    checks = ksptest.Checks()

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Construction Ground on once", log.get("Construction Ground on") == "1",
                 detail=log.get("Construction Ground on", "not read"))
    moves = ksptest.number(log.get("Moving Vessel"))
    checks.check("KSP put the base back on the ground %d time at most" % MOVES_MAX,
                 moves is not None and moves <= MOVES_MAX, detail=log.get("Moving Vessel", "not read"))

    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)

    row = (tables.get("Saved again with this mod", [[]])[0] or [{}])[0]
    moved = constructionground.first(row.get("*Moved*"))
    checks.check("the anchor comes to rest within %g mm of where the save put it" % MOVED_MAX_MM,
                 moved is not None and abs(moved) <= MOVED_MAX_MM, detail=row.get("*Moved*", "not read"))
    tilts = tables.get("Tilt of each part", [[]])[0]
    checks.check("the tilt of every part read", len(tilts) == len(constructionground.PARTS)
                 and all(constructionground.first(r["tilt"]) is not None for r in tilts), detail=str(tilts))

    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))

    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["situation"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["situation"], v["parts"]) for v in vessels if v["save"] == "started from")
    wanted = sorted((name, "LANDED", str(parts)) for name, parts in constructionground.LANDED.items())
    checks.check("the save holds the base, Bill and the pod, landed, as the save it started from",
                 after == before == wanted, detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
