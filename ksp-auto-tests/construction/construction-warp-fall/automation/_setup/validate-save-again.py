"""Validates the save of "Checking Construction Warp Fall" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the rovers and Bill at
rest, each rover with all its parts, its physicsless parts among them, this mod running, nothing of it left in the
save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionwarpfall  # noqa: E402
from constructionwarpfall import ksptest  # noqa: E402

REST_MAX_S = 120


def main():
    cc = constructionwarpfall
    tables = cc.read_markdown(sys.argv[1])
    checks = ksptest.Checks()
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Construction Warp Fall on once", log.get("Construction Warp Fall on") == "1",
                 detail=log.get("Construction Warp Fall on", "not read"))
    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)
    rovers = {r["rover"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    for rover in cc.ROVERS:
        row = rovers.get(rover, {})
        checks.check("%s holds its %d parts, its %d physicsless parts among them"
                     % (rover, cc.CRAFT[rover], len(cc.PHYSICSLESS[rover])),
                     row.get("parts") == str(cc.CRAFT[rover])
                     and row.get("physicsless parts") == str(len(cc.PHYSICSLESS[rover])),
                     detail="%s parts, %s physicsless" % (row.get("parts"), row.get("physicsless parts")))
    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))
    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "started from")
    wanted = sorted((name, str(parts)) for name, parts in cc.CRAFT.items())
    checks.check("the save holds both rovers and Bill, as the save it started from",
                 after == before == wanted, detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
