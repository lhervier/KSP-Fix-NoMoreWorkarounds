"""Validates the saves of Real Solar System made again with this mod, from the Markdown of extract-rss-save-again.py
alone.

    python extract-rss-save-again.py rss-save-again.txt rss-save-again.log.gz > out.md
    python validate-rss-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: every save the pages load made, its craft at rest on
this mod's ground, the same craft in the same situations as in the save it starts from, and what this mod wrote into
it taken out (but for the save of the switching page); Real Solar System and this mod both running. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

REST_MAX_S = 120
# Made under Real Solar System 20.1.3, the craft come to rest where the ground of the release played lies: the rover of
# the driving page 382 mm higher, the capsule of the Moon set 135 mm lower by KSP itself (2026-12-06). A craft thrown
# by its loading would go far beyond.
MOVED_MAX_MM = 1000


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Terrain fix installed once", log.get("Terrain installed") == "1",
                 detail=log.get("Terrain installed", "not read"))
    checks.check("KSP.log: its safeguard never left a terrain as stock builds it", log.get("correction refused") == "0",
                 detail=log.get("correction refused", "not read"))
    version = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}.get(
        "RealSolarSystem", "not read")
    checks.check("KSP.log: Real Solar System loaded", version not in ("not read", "not loaded"), detail=version)

    saves = {r["save"]: r for r in tables.get("The saves", [[]])[0]}
    wanted = [terrain.saved_again(s) for s in terrain.RSS_STARTS]
    checks.check("the %d saves made" % len(wanted), sorted(saves) == sorted(wanted),
                 detail=", ".join(s for s in wanted if s not in saves) or "all")
    slow = [s for s, r in saves.items() if (ksptest.number(r["rest (s)"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("the craft come to rest in every save", not slow, detail="not at rest: %s" % (", ".join(slow) or "none"))
    changed = ["%s (%s → %s)" % (s, r["craft before"], r["craft after"]) for s, r in saves.items()
               if r["craft before"] != r["craft after"] or r["craft after"] == "none"]
    checks.check("every save holds the craft of the save it starts from, in the same situations, with their parts",
                 not changed, detail="; ".join(changed) or "all")
    kept = [terrain.saved_again(s) for s in terrain.RSS_KEEPS_THIS_MOD]
    left = ["%s (%s nodes, %s skipGroundPositioning True)" % (s, r["nodes left"], r["skipGroundPositioning True"])
            for s, r in saves.items() if s not in kept and (r["nodes left"] != "0" or r["skipGroundPositioning True"] != "0")]
    checks.check("what this mod wrote taken out of every save but %s" % ", ".join(kept), not left,
                 detail="; ".join(left) or "none left")

    rows = {r["save"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    thrown = ["%s %s mm" % (s, r["*Moved*"]) for s, r in rows.items()
              if ksptest.number(r["*Moved*"]) is None or abs(ksptest.number(r["*Moved*"])) > MOVED_MAX_MM]
    checks.check("the craft recorded follow the ground, not thrown: Moved within %d mm" % MOVED_MAX_MM, not thrown,
                 detail="; ".join(thrown) or ", ".join("%s %s" % (s, r["*Moved*"]) for s, r in rows.items()))
    checks.exit()


if __name__ == "__main__":
    main()
