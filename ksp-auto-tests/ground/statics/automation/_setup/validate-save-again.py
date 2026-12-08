"""Validates a save of "Checking the statics: loading the same save" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py kerbin-save-again.txt kerbin-save-again.log.gz > out.md
    python validate-save-again.py out.md --install fix

--install names the install the save was made in: fix (Kerbin), kk-fix (the Mun, with Kerbal Konstructs). One PASS
or FAIL per claim, exit code 0 when every claim passes: a save the page can load, both craft at rest on this mod's
ground and in the situation the save they started from gives them, nothing of this mod left in it. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

REST_MAX_S = 120
# Made without this mod, the craft lie a few centimetres inside or above its ground, and come to rest that much
# higher or lower: 29 and 6 mm on Kerbin, 68 and 25 mm on the Mun in the campaign before (Moved with this mod). A craft
# thrown by its loading would go far beyond.
MOVED_MAX_MM = 200
# The two craft of the save, each a Mk1 command pod on an FL-T100 tank.
CRAFT, PARTS = 2, 2


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract-save-again.py wrote")
    parser.add_argument("--install", required=True, choices=["fix", "kk-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Statics fix installed once", log.get("Statics installed") == "1",
                 detail=log.get("Statics installed", "not read"))
    checks.check("KSP moved no craft itself", log.get("Moving Vessel") == "0",
                 detail=log.get("Moving Vessel", "not read"))
    if options.install == "kk-fix":
        version = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}.get(
            "KerbalKonstructs", "not read")
        checks.check("KSP.log: Kerbal Konstructs loaded", version not in ("not read", "not loaded"), detail=version)

    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("both craft come to rest", seconds is not None and seconds <= REST_MAX_S
                 and rest[0]["craft read"] == str(CRAFT),
                 detail="%s s, %s craft" % (seconds, rest[0]["craft read"] if rest else "no"))

    row = (tables.get("Saved again with this mod", [[]])[0] or [{}])[0]
    moved = ksptest.number(row.get("*Moved*"))
    checks.check("the craft follows the ground, not thrown: Moved within %d mm" % MOVED_MAX_MM,
                 moved is not None and abs(moved) <= MOVED_MAX_MM, detail="%s mm" % row.get("*Moved*"))

    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save, skipGroundPositioning as in the save it started from",
                 strip.get("nodes left") == "0" and strip.get("skipGroundPositioning changed") == "0",
                 detail="%s node(s) taken out, %s left, %s flag(s) changed" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning changed")))

    # The craft on the runway of the KSC starts in PRELAUNCH, where a launch from the Spaceplane Hangar leaves it. Pushed
    # out of this mod's ground at the load, it leaves the ground for an instant, and KSP then gives it LANDED for good
    # (Vessel.updateSituation keeps PRELAUNCH only for a craft that never stopped being landed and slow): still parked
    # on the runway, and the page loads it so on both installs.
    vessels = tables.get("The save on the disk", [[]])[0]
    after = [(v["situation"], v["parts"]) for v in vessels if v["save"] == "saved again"]
    before = [(v["situation"], v["parts"]) for v in vessels if v["save"] == "started from"]
    checks.check("the save holds both craft, of %d parts each, landed as in the save it started from" % PARTS,
                 len(after) == CRAFT and len(before) == CRAFT and all(s in ("LANDED", "PRELAUNCH") and p == str(PARTS)
                                                                    for s, p in after + before),
                 detail="saved again: %s; started from: %s" % (sorted(after), sorted(before)))
    checks.exit()


if __name__ == "__main__":
    main()
