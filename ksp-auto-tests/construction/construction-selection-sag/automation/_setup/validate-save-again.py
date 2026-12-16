"""Validates the save of "Checking Construction Selection Sag" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the frame and the kerbals
at rest, the frame raised on its short girder, none of its colliders a trigger, this mod running, nothing of it left in
the save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionselectionsag  # noqa: E402
from constructionselectionsag import ksptest  # noqa: E402

REST_MAX_S = 120
# The XL girder rises 9.2° above flat on the short girder in the save made without this mod (its tilt 80.85° from
# the vertical, read 2026-11-04); lying flat, 0°.
RAISED_MIN_DEG = 7


def main():
    cc = constructionselectionsag
    tables = cc.read_markdown(sys.argv[1])
    checks = ksptest.Checks()
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Construction Selection Sag on once", log.get("Construction Selection Sag on") == "1",
                 detail=log.get("Construction Selection Sag on", "not read"))
    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)
    row = (tables.get("Saved again with this mod", [[]])[0] or [{}])[0]
    raised = cc.first(row.get("the XL girder above flat"))
    checks.check("the frame raised on its short girder, the XL girder more than %g° above flat" % RAISED_MIN_DEG,
                 raised is not None and raised > RAISED_MIN_DEG, detail=row.get("the XL girder above flat", "not read"))
    checks.check("none of the colliders of the short girder is a trigger",
                 cc.first(row.get("triggers, short girder")) == 0, detail=row.get("triggers, short girder", "not read"))
    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))
    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "started from")
    wanted = sorted((name, str(parts)) for name, parts in cc.CRAFT.items())
    checks.check("the save holds the frame, Bill, Bob and Jebediah, as the save it started from",
                 after == before == wanted, detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
