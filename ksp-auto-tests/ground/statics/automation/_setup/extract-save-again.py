"""Extracts the results of a save of "Checking the statics: loading the same save" made again with this mod, from the
raw log of run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py kerbin-save-again.txt kerbin-save-again.log.gz > out.md

First the table the page shows: where the craft the save opens on came to rest, read by KSP Diag - Landed Vessel.
Then a section the page does not show (validate-save-again.py reads it): what this mod wrote in KSP.log, the versions
of Kerbal Konstructs and what it requires, the time both craft took to come to rest, what was taken out of the save,
and the craft of the save as the game wrote it on the disk against those of the save it started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

LANDED = ("LANDED", "PRELAUNCH", "SPLASHED")


def main():
    raw, log = sys.argv[1], sys.argv[2]
    sections = dict(ksptest.parse_log(raw))
    records = {e["source"]: e["data"] for e in sections.get("records", [])}
    landed = records.get("landedvessel_record")
    saved = {e["source"]: e["data"] for e in sections.get("save", [])}

    print("## Saved again with this mod")
    print()
    print(ksptest.table(["*On rails*", "*Settled*", "*Moved*", "*Highest*"], [[
        statics.mm(statics.value(landed, "OnRailsMm")), statics.mm(statics.value(landed, "SettledMm")),
        statics.mm3(statics.value(landed, "MovedMm")), statics.mm3(statics.value(landed, "HighestMm"))]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, statics.STATICS_INSTALLED))],
        ["Moving Vessel", len(ksptest.log_lines(log, r"ground contact! - error\. Moving Vessel"))]]))
    print()
    print("### Versions")
    print()
    print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                  in ksptest.log_versions(log, statics.KK_VERSIONS).items()]))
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
    after, before = strip.get("skipGroundPositioning", {}), strip.get("skipGroundPositioning before", {})
    print(ksptest.table(["nodes taken out", "nodes left", "skipGroundPositioning changed"], [[
        strip.get("removed", "none"), strip.get("left", "none"),
        sum(1 for pid, flag in after.items() if before.get(pid) != flag) if strip else "none"]]))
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
