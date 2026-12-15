"""Validates the save of "Checking Construction Snap" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md [page]

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the arm and Bill at rest
on the pad, the TD-12 on its node, this mod running, nothing of it left in the save. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionsnap  # noqa: E402
from constructionsnap import ksptest  # noqa: E402

REST_MAX_S = 120
# Launched from its craft, the TD-12 sits on the top node of its tank, its origin 1.0317 m from the tank's along the
# arm, on its axis to a tenth of a millimetre, at 0°: the joint holds it there, the arm sagging under it. Loaded again
# with this mod, it stays there.
ALONG_M = 1.0317
ALONG_WITHIN_M = 0.001
ASIDE_MAX_MM = 1
ANGLE_MAX_DEG = 0.1


def main():
    cd = constructionsnap
    tables = cd.read_markdown(sys.argv[1])
    page = sys.argv[2] if len(sys.argv) > 2 else cd.CLICK
    checks = ksptest.Checks()
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Construction Snap on once", log.get("Construction Snap on") == "1",
                 detail=log.get("Construction Snap on", "not read"))
    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)
    rows = tables.get("Saved again with this mod", [[]])[0]
    checks.check("every TD-12 of the page read", sorted(r["TD-12"] for r in rows) == sorted(str(p) for p in cd.READ[page]),
                 detail=str([r["TD-12"] for r in rows]))
    for row in rows:
        along, aside = cd.first(row.get("along the arm")), cd.first(row.get("aside the axis"))
        angle = cd.first(row.get("angle between the nodes"))
        checks.check("TD-12 %s sits on the node of its tank: %g m along the arm, within %g mm of its axis and %g°"
                     % (row["TD-12"], ALONG_M, ASIDE_MAX_MM, ANGLE_MAX_DEG),
                     along is not None and abs(along - ALONG_M) <= ALONG_WITHIN_M and aside is not None
                     and aside <= ASIDE_MAX_MM and angle is not None and angle <= ANGLE_MAX_DEG,
                     detail="%s, %s, %s" % (row.get("along the arm"), row.get("aside the axis"),
                                            row.get("angle between the nodes")))
    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))
    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "started from")
    wanted = sorted((name, str(parts)) for name, parts in cd.CRAFTS[page].items())
    checks.check("the save holds the arm(s) and Bill, on the pad, as the save it started from",
                 after == before == wanted, detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
