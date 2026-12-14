"""Extracts the results of a save of "Checking Construction Ground" made again with this mod, from the raw log of
run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md

First the tables the page shows: where the anchor came to rest, read by KSP Diag - Landed Vessel, and the tilt of every
part of the base. Then a section the page does not show (validate-save-again.py reads it): what KSP.log says, the
time every craft took to come to rest, what was taken out of the save, and the landed craft of the save as the game
wrote it on the disk against those of the save it started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionground  # noqa: E402
from constructionground import ksptest  # noqa: E402


def main():
    raw, log = sys.argv[1], sys.argv[2]
    sections = dict(ksptest.parse_log(raw))
    loaded = sections.get("load", [])
    record = next((e["data"] for e in loaded if e["source"] == "landedvessel_record"), None) or {}
    tilts = constructionground.tilts(loaded)
    saved = {e["source"]: e["data"] for e in sections.get("save", [])}
    mm, degrees = constructionground.mm, constructionground.degrees

    print("## Saved again with this mod")
    print()
    print(ksptest.table(["*On rails*", "*Settled*", "*Moved*", "*Highest*"], [[
        mm(record.get("OnRailsMm")), mm(record.get("SettledMm")), mm(record.get("MovedMm")),
        mm(record.get("HighestMm"))]]))
    print()
    print("### Tilt of each part")
    print()
    print(ksptest.table(["part", "tilt"], [[label, degrees(tilts.get(label))]
                                           for label, _ in constructionground.PARTS]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))]
                                            for name, pattern in constructionground.LOG]))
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
            if vessel.get("sit") == "LANDED":
                rows.append([which, vessel["name"], vessel["sit"], len(vessel["parts"])])
    print(ksptest.table(["save", "vessel", "situation", "parts"], rows))


if __name__ == "__main__":
    main()
