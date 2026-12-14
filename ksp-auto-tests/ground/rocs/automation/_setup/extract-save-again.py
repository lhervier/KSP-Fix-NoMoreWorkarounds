"""Extracts the results of rocs-loading-save-again, the save of "Checking the ROCs: loading the same save" made again
with this mod, from the raw log of run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md

First the table the page shows: where the kerbal came to rest, read by KSP Diag - Landed Vessel. Then a section the
page does not show (validate-save-again.py reads it): what this mod wrote in KSP.log, the time both craft took to come
to rest, what was taken out of the save, and the landed craft of the save as the game wrote it on the disk against
those of the save it started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import rocs  # noqa: E402
from rocs import ksptest  # noqa: E402

LANDED = ("LANDED", "PRELAUNCH", "SPLASHED")


def main():
    raw, log = sys.argv[1], sys.argv[2]
    terrain = rocs.terrain_module()
    sections = dict(ksptest.parse_log(raw))
    records = {e["source"]: e["data"] for e in sections.get("records", [])}
    landed = records.get("landedvessel_record")
    saved = {e["source"]: e["data"] for e in sections.get("save", [])}

    print("## Saved again with this mod")
    print()
    print(ksptest.table(["*On rails*", "*Settled*", "*Moved*", "*Highest*"], [[
        terrain.mm3(terrain.value(landed, "OnRailsMm")), terrain.mm3(terrain.value(landed, "SettledMm")),
        terrain.mm3(terrain.value(landed, "MovedMm")), terrain.mm3(terrain.value(landed, "HighestMm"))]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Terrain installed", len(ksptest.log_lines(log, terrain.TERRAIN_INSTALLED))],
        ["Moving Vessel", len(ksptest.log_lines(log, r"ground contact! - error\. Moving Vessel"))]] +
        [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in rocs.ROCS_LOG]))
    print()
    print("### Rest")
    print()
    rest = [e["data"] for e in sections.get("rest", []) if e["source"] == "rest"]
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
            if vessel.get("sit") in LANDED:
                rows.append([which, vessel["name"], vessel["sit"], len(vessel["parts"])])
    print(ksptest.table(["save", "vessel", "situation", "parts"], rows))


if __name__ == "__main__":
    main()
