"""Extracts the results of the save of "Checking Construction Drift" made again with this mod, from the raw log of
run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md

First the table the page shows: how the TD-12 sits on its tank, and the sag of the tank. Then a section the page does
not show (validate-save-again.py reads it): what KSP.log says, the time every craft took to come to rest, what was
taken out of the save, and the craft of the save as the game wrote it on the disk against those of the save it
started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructiondrift  # noqa: E402
from constructiondrift import ksptest  # noqa: E402


def main():
    raw, log = sys.argv[1], sys.argv[2]
    sections = dict(ksptest.parse_log(raw))
    loaded = sections.get("load", [])
    saved = {e["source"]: e["data"] for e in sections.get("save", [])}
    cd = constructiondrift
    part = cd.located(loaded, cd.EDITED_PART) or {}
    tank = cd.located(loaded, cd.TANK) or {}
    attachment = part.get("attachment") or {}
    gap = attachment.get("nodeGap")

    print("## Saved again with this mod")
    print()
    print(ksptest.table(["gap between the nodes", "angle between the nodes", "sag of the tank"], [[
        cd.millimetres(None if gap is None else gap * 1000), cd.degrees(attachment.get("nodeAngle")),
        cd.degrees(None if tank.get("tilt") is None else tank["tilt"] - 90)]]))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in cd.LOG]))
    print()
    print("### Rest")
    print()
    rest = [e["data"] for e in loaded if e["source"] == "rest"]
    print(ksptest.table(["seconds", "craft read"], [["none" if r.get("timeout") else r["seconds"],
                                                     len(r.get("vessels", []))] for r in rest]))
    print()
    print("### This mod taken out")
    print()
    strip = saved.get("strip", {})
    print(ksptest.table(["nodes taken out", "nodes left", "skipGroundPositioning True"], [[
        strip.get("removed", "none"), strip.get("left", "none"), strip.get("skipGroundPositioning True", "none")]]))
    print()
    print("### The save on the disk")
    print()
    rows = []
    for which, key in (("saved again", "file"), ("started from", "file before")):
        for vessel in (saved.get(key) or {}).get("vessels", []):
            if vessel.get("sit") in cd.SITUATIONS:
                rows.append([which, vessel["name"], vessel["sit"], len(vessel["parts"])])
    print(ksptest.table(["save", "vessel", "situation", "parts"], rows))


if __name__ == "__main__":
    main()
