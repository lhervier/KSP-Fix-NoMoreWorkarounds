"""Validates the save of "Checking Construction Collider" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the stand and Bill at rest,
the stand on its three feet, none of their colliders a trigger, this mod running, nothing of it left in the save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructioncollider  # noqa: E402
from constructioncollider import ksptest  # noqa: E402

REST_MAX_S = 120
# The stand stands on its three feet, its pod within 0.03° of the vertical while probing, 2026-12-15.
UPRIGHT_MAX_DEG = 2


def main():
    cc = constructioncollider
    tables = cc.read_markdown(sys.argv[1])
    checks = ksptest.Checks()
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Construction Collider on once", log.get("Construction Collider on") == "1",
                 detail=log.get("Construction Collider on", "not read"))
    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)
    row = (tables.get("Saved again with this mod", [[]])[0] or [{}])[0]
    leaning = cc.first(row.get("the pod leaning"))
    checks.check("the stand stands on its feet, the pod within %g° of the vertical" % UPRIGHT_MAX_DEG,
                 leaning is not None and leaning <= UPRIGHT_MAX_DEG, detail=row.get("the pod leaning", "not read"))
    feet = [row.get("triggers, foot %d" % foot) for foot in cc.FEET]
    checks.check("none of the colliders of the three feet is a trigger",
                 all(cc.first(cell) == 0 for cell in feet), detail=", ".join(str(cell) for cell in feet))
    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))
    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "started from")
    wanted = sorted((name, str(parts)) for name, parts in cc.CRAFT.items())
    checks.check("the save holds the stand, Bill and the pod on the Mun, as the save it started from",
                 after == before == wanted, detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
