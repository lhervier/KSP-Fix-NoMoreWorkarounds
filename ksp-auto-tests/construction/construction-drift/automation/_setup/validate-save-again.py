"""Validates the save of "Checking Construction Drift" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the arm and Bill at rest
on the pad, the TD-12 on its node, this mod running, nothing of it left in the save. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructiondrift  # noqa: E402
from constructiondrift import ksptest  # noqa: E402

REST_MAX_S = 120
# Launched from its craft, the TD-12 sits on the node of its tank to a tenth of a millimetre (0.09 mm, 0°): the joint
# holds it there, the arm sagging under it. Loaded again with this mod, it stays there.
GAP_MAX_MM = 1
ANGLE_MAX_DEG = 0.1


def main():
    cd = constructiondrift
    tables = cd.read_markdown(sys.argv[1])
    checks = ksptest.Checks()
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Construction Drift on once", log.get("Construction Drift on") == "1",
                 detail=log.get("Construction Drift on", "not read"))
    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)
    row = (tables.get("Saved again with this mod", [[]])[0] or [{}])[0]
    gap, angle = cd.first(row.get("gap between the nodes")), cd.first(row.get("angle between the nodes"))
    checks.check("the TD-12 sits on the node of its tank: gap within %g mm, angle within %g°" % (GAP_MAX_MM,
                                                                                               ANGLE_MAX_DEG),
                 gap is not None and gap <= GAP_MAX_MM and angle is not None and angle <= ANGLE_MAX_DEG,
                 detail="%s, %s" % (row.get("gap between the nodes"), row.get("angle between the nodes")))
    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))
    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "started from")
    wanted = sorted((name, str(parts)) for name, parts in cd.CRAFT.items())
    checks.check("the save holds the arm and Bill, on the pad, as the save it started from",
                 after == before == wanted, detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
